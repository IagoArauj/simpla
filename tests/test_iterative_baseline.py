import csv
import json
from uuid import uuid4

import pytest
import yaml

import main as executor
from config import PROJECT_ROOT, load_effective_config
from core.providers import ModelClientFactory, ModelClients, SimulatedModelClient
from core.schemas import DocumentInput, ModelRole, WorkflowType
from core.simplificacao import LinguagemSimplesGraph

CONFIGS = PROJECT_ROOT / "configs"
GPTOSS = CONFIGS / "baseline_iterative_porsimplessent_gptoss.yaml"
DOCUMENT = DocumentInput(document_id="1", text="O prazo estabelecido é de cinco dias.")
VERSIONS = ["O prazo estabelecido é de 5 dias.", "O prazo é de cinco dias.", "O prazo é de 5 dias."]


@pytest.mark.parametrize("model, reference", [
    ("gptoss", "baseline_porsimplessent_gptoss.yaml"),
    ("qwen", "baseline_porsimplessent_qwen.yaml"),
    ("mistral_nemo", "baseline_porsimplessent_mistral_nemo.yaml"),
    ("nemotron", "openrouter_porsimplessent_nemotron.yaml"),
])
def test_iterative_config_preserves_model_settings(model, reference):
    effective, _ = load_effective_config(CONFIGS / f"baseline_iterative_porsimplessent_{model}.yaml", environ={})
    original, _ = load_effective_config(CONFIGS / reference, environ={})
    config = effective.to_run_config()
    assert config.type == WorkflowType.SINGLEAGENT_ITERATIVE
    assert config.active_roles == (ModelRole.SIMPLIFIER,)
    assert config.models.simplifier == original.models.simplifier
    assert effective.corpus == original.corpus
    assert effective.execution.directory != original.execution.directory
    assert config.prompts.simplifier.name == "simplificador_single_agent.txt"
    assert config.max_revisions == 3
    branch, = config.branches
    assert branch.branch_id == "aggressive"


@pytest.mark.parametrize("budget", [1, 3, 30])
def test_same_model_and_system_prompt_review_previous_version(budget):
    baseline, _ = load_effective_config(CONFIGS / "baseline_porsimplessent_gptoss.yaml", environ={})
    effective, _ = load_effective_config(GPTOSS, environ={})
    standard = SimulatedModelClient([VERSIONS[0]])
    versions = (VERSIONS + [VERSIONS[-1]] * budget)[:budget]
    iterative = SimulatedModelClient(versions)

    LinguagemSimplesGraph.run(
        DOCUMENT, config=baseline.to_run_config(),
        clients=ModelClients(analyzer=None, simplifier=standard, evaluator=None),
    )
    config = effective.to_run_config()
    config.max_revisions = budget
    result = LinguagemSimplesGraph.run(
        DOCUMENT, config=config,
        clients=ModelClients(analyzer=None, simplifier=iterative, evaluator=None),
    )
    assert len(iterative.calls) == result.usage.llm_calls == budget
    assert iterative.calls[0] == standard.calls[0]
    for index, messages in enumerate(iterative.calls[1:], start=1):
        assert messages[:2] == standard.calls[0]
        assert messages[2].content == versions[index - 1]
        assert messages[3].content == iterative.calls[1][3].content
    branch, = result.branches
    assert branch.execution_status == "completed"
    assert branch.termination_reason == "revision_limit"
    assert branch.quality_verdict == "not_evaluated"
    assert branch.final_text == versions[-1]
    assert [attempt.simplified_text for attempt in branch.attempts] == versions
    assert [attempt.attempt_number for attempt in branch.attempts] == list(range(1, budget + 1))
    assert all(attempt.evaluation_call_id is None for attempt in branch.attempts)


def test_empty_revision_preserves_history_without_completing_branch():
    effective, _ = load_effective_config(GPTOSS, environ={})
    client = SimulatedModelClient([VERSIONS[0], "  ", VERSIONS[2]])
    result = LinguagemSimplesGraph.run(
        DOCUMENT, config=effective.to_run_config(),
        clients=ModelClients(analyzer=None, simplifier=client, evaluator=None),
    )
    branch, = result.branches
    assert branch.execution_status == "failed"
    assert branch.termination_reason == "invalid_response"
    assert len(client.calls) == len(branch.attempts) == 2
    assert branch.final_text is None
    assert branch.attempts[0].simplified_text == VERSIONS[0]
    assert branch.attempts[1].simplified_text is None


@pytest.mark.parametrize("flag", ["analyzer_enabled", "evaluator_enabled"])
def test_iterative_baseline_rejects_other_agents(tmp_path, flag):
    payload = yaml.safe_load(GPTOSS.read_text(encoding="utf-8"))
    payload["workflow"][flag] = True
    path = tmp_path / "invalid.yaml"
    path.write_text(yaml.safe_dump(payload), encoding="utf-8")
    with pytest.raises(ValueError, match="não permite analisador nem avaliador"):
        load_effective_config(path, environ={})


def test_iterative_cli_records_versions_and_resumes(tmp_path, monkeypatch):
    payload = yaml.safe_load(GPTOSS.read_text(encoding="utf-8"))
    payload["models"]["simplifier"].update(provider="simulated", api_key_env=None)
    config_path = tmp_path / "iterative.yaml"
    config_path.write_text(yaml.safe_dump(payload), encoding="utf-8")
    corpus = tmp_path / "corpus.jsonl"
    corpus.write_text(json.dumps({"production_id": 1, "original_text": DOCUMENT.text}) + "\n", encoding="utf-8")
    factory = ModelClientFactory(simulated_scripts={ModelRole.SIMPLIFIER: VERSIONS})
    monkeypatch.setattr(executor, "ModelClientFactory", lambda: factory)
    run_id = str(uuid4())
    args = ["--config", str(config_path), "--corpus", str(corpus), "--output-dir", str(tmp_path),
            "--run-id", run_id]
    executor.main(args, required_workflow=WorkflowType.SINGLEAGENT_ITERATIVE)
    executor.main([*args, "--resume"], required_workflow=WorkflowType.SINGLEAGENT_ITERATIVE)
    run = tmp_path / run_id
    line, = (run / "results.jsonl").read_text(encoding="utf-8").splitlines()
    branch, = json.loads(line)["branches"]
    assert [attempt["simplified_text"] for attempt in branch["attempts"]] == VERSIONS
    assert branch["final_text"] == VERSIONS[-1]
    assert branch["quality_verdict"] == "not_evaluated"
    with (run / "metadata_per_text.csv").open(encoding="utf-8") as stream:
        metadata, = list(csv.DictReader(stream))
    assert metadata["llm_calls"] == "3"
    manifest = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["effective_config"]["workflow"]["type"] == "singleagent_iterative"
