import csv
import json
from pathlib import Path
from uuid import uuid4

import pytest
import yaml

import main as executor
from config import CliOverrides, PROJECT_ROOT, build_manifest, load_effective_config, prepare_run_directory
from core.providers import ModelClientFactory
from core.schemas import ModelRole, WorkflowType

BASELINE = PROJECT_ROOT / "configs/baseline_porsimplessent.yaml"


def test_baseline_config_uses_only_simplifier():
    config, source = load_effective_config(
        BASELINE,
        environ={"LSG_ANALYZER_TIMEOUT_SECONDS": "not-a-number", "LSG_EVALUATOR_PROMPT": "absent"},
        cli=CliOverrides(model="openai/test"),
    )
    runtime = config.to_run_config()
    assert runtime.active_roles == (ModelRole.SIMPLIFIER,)
    assert runtime.model(ModelRole.SIMPLIFIER).name == "openai/test"
    assert config.prompts.simplifier.name == "simplificador_single_agent.txt"
    assert config.prompts.analyzer is config.prompts.evaluator is None
    assert config.models.analyzer is config.models.evaluator is None
    manifest = build_manifest(config, config_source=source, run_id=uuid4())
    assert set(manifest["prompt_hashes"]) == {"simplifier"}
    assert manifest["effective_config"]["workflow"]["type"] == "singleagent"


def test_baseline_end_to_end_and_resume(tmp_path, monkeypatch):
    payload = yaml.safe_load(BASELINE.read_text(encoding="utf-8"))
    payload["workflow"]["branches"] = payload["workflow"]["branches"][-1:]
    payload["models"]["simplifier"].update(provider="simulated", api_key_env=None)
    config_path = tmp_path / "baseline.yaml"
    config_path.write_text(yaml.safe_dump(payload), encoding="utf-8")
    corpus = tmp_path / "corpus.jsonl"
    corpus.write_text('{"production_id": 1, "original_text": "Versão original."}\n', encoding="utf-8")
    factory = ModelClientFactory(simulated_scripts={ModelRole.SIMPLIFIER: ["Versão simples."]})
    monkeypatch.setattr(executor, "ModelClientFactory", lambda: factory)
    run_id = str(uuid4())
    args = ["--config", str(config_path), "--corpus", str(corpus), "--output-dir", str(tmp_path / "runs"),
            "--run-id", run_id]
    executor.main(args, required_workflow=WorkflowType.SINGLEAGENT)
    executor.main([*args, "--resume"], required_workflow=WorkflowType.SINGLEAGENT)
    run = tmp_path / "runs" / run_id
    rows = (run / "results.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(rows) == 1
    result = json.loads(rows[0])
    assert result["analysis_call_id"] is None
    assert result["usage"]["llm_calls"] == 1
    branch, = result["branches"]
    assert branch["branch_id"] == "aggressive"
    assert branch["final_text"] == "Versão simples."
    assert branch["quality_verdict"] == "not_evaluated"
    assert branch["termination_reason"] == "no_evaluation"
    with (run / "metadata_per_text.csv").open(encoding="utf-8") as stream:
        metadata, = list(csv.DictReader(stream))
    assert metadata["llm_calls"] == "1"


@pytest.mark.parametrize("change", ["empty", "duplicate", "enable_analyzer"])
def test_invalid_workflow_is_rejected(tmp_path, change):
    payload = yaml.safe_load(BASELINE.read_text(encoding="utf-8"))
    workflow = payload["workflow"]
    if change == "empty":
        workflow["branches"] = []
    elif change == "duplicate":
        workflow["branches"].append(workflow["branches"][0])
    else:
        workflow["analyzer_enabled"] = True
    path = tmp_path / "bad.yaml"
    path.write_text(yaml.safe_dump(payload), encoding="utf-8")
    with pytest.raises(ValueError):
        load_effective_config(path, environ={})


def test_legacy_full_config_resume_but_not_ablation(tmp_path):
    import hashlib

    source = PROJECT_ROOT / "configs/openrouter.yaml"
    run_id = uuid4()
    cli = CliOverrides(execution_directory=tmp_path)
    config, _ = load_effective_config(source, environ={}, cli=cli)
    manifest = build_manifest(config, config_source=source, run_id=run_id)
    legacy = json.loads(json.dumps(manifest))
    for key in ("type", "analyzer_enabled", "evaluator_enabled"):
        del legacy["effective_config"]["workflow"][key]
    covered = {key: legacy[key] for key in ("effective_config", "corpus_hash", "prompt_hashes", "schema_versions")}
    legacy["compatibility_hash"] = hashlib.sha256(json.dumps(
        covered, sort_keys=True, ensure_ascii=False, separators=(",", ":")
    ).encode("utf-8")).hexdigest()
    directory = prepare_run_directory(config, legacy, resume=False)
    assert prepare_run_directory(config, manifest, resume=True) == directory
    ablation = yaml.safe_load(source.read_text(encoding="utf-8"))
    ablation["workflow"]["analyzer_enabled"] = False
    new_source = tmp_path / "ablation.yaml"
    new_source.write_text(yaml.safe_dump(ablation), encoding="utf-8")
    changed, _ = load_effective_config(new_source, environ={}, cli=cli)
    assert changed.models.analyzer is None
    with pytest.raises(ValueError, match="Retomada recusada"):
        prepare_run_directory(changed, build_manifest(changed, config_source=new_source, run_id=run_id), resume=True)


def test_baseline_rejects_multiagent_before_creating_clients():
    with pytest.raises(SystemExit) as caught:
        executor.main(["--config", "configs/openrouter.yaml"], required_workflow=WorkflowType.SINGLEAGENT)
    assert caught.value.code == 2
