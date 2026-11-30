from __future__ import annotations

import json
from pathlib import Path

import pytest
from langchain.messages import AIMessage, HumanMessage, SystemMessage

from core.providers import (
    ConfigurationError,
    ModelClients,
    ModelResponse,
    SimulatedModelClient,
    TokenUsage as ProviderTokenUsage,
    TransientError,
)
from core.schemas import (
    BranchId,
    DocumentInput,
    ExecutionStatus,
    PromptPaths,
    QualityVerdict,
    RunConfig,
    TerminationReason,
)
from core.simplificacao import LinguagemSimplesGraph


DOCUMENT = DocumentInput(document_id="variante", text="O prazo é de cinco dias.")
ANALYSIS = '{"blocked": false, "must_keep": ["prazo de cinco dias"]}'
SIMPLIFIED = "O prazo é de 5 dias."
APPROVED = '{"status": "approved", "issues": []}'
REJECTED = (
    '{"status":"rejected","issues":[{"type":"readability",'
    '"excerpt":"O prazo","problem":"Ainda está complexo.",'
    '"required_fix":"Use palavras mais comuns."}]}'
)
PROMPTS = {role: f"Prompt de teste: {role}" for role in ("analyzer", "simplifier", "evaluator")}


def make_config(tmp_path: Path, branch_ids: tuple[BranchId, ...], **overrides) -> RunConfig:
    model = {"model_name": "fake", "model_provider": "simulated"}
    defaults = RunConfig(**model)
    paths = {role: tmp_path / f"{role}.txt" for role in PROMPTS}
    for role, path in paths.items():
        path.write_text(PROMPTS[role], encoding="utf-8")
    return RunConfig(
        **model,
        prompts=PromptPaths(**paths),
        branches=tuple(defaults.branch(branch_id) for branch_id in branch_ids),
        **overrides,
    )


def with_usage(content: str, role: str) -> ModelResponse:
    return ModelResponse(
        content=content,
        usage=ProviderTokenUsage(input_tokens=2, output_tokens=3),
        request_id=f"request-{role}",
        finish_reason="stop",
    )


@pytest.mark.parametrize(
    ("workflow_type", "flags", "branch_ids", "has_analyzer", "has_evaluator"),
    [
        pytest.param(
            "singleagent", {}, (BranchId.AGGRESSIVE, BranchId.SIMPLE), False, False,
            id="singleagent-defaults",
        ),
        pytest.param(
            "multiagent", {"analyzer_enabled": False, "evaluator_enabled": False},
            (BranchId.AGGRESSIVE,), False, False, id="simplifier-only",
        ),
        pytest.param(
            "multiagent", {"evaluator_enabled": False},
            (BranchId.SIMPLE, BranchId.AGGRESSIVE), True, False, id="without-evaluator",
        ),
        pytest.param(
            "multiagent", {"analyzer_enabled": False},
            (BranchId.MODERATE,), False, True, id="without-analyzer",
        ),
        pytest.param(
            "multiagent", {}, (BranchId.MODERATE, BranchId.AGGRESSIVE), True, True,
            id="full-graph-subset",
        ),
    ],
)
def test_workflow_variants(
    tmp_path, workflow_type, flags, branch_ids, has_analyzer, has_evaluator,
) -> None:
    config = make_config(tmp_path, branch_ids, type=workflow_type, **flags)
    analyzer = (
        SimulatedModelClient([with_usage(ANALYSIS, "analyzer")]) if has_analyzer else None
    )
    simplifier = SimulatedModelClient([with_usage(SIMPLIFIED, "simplifier")] * len(branch_ids))
    evaluator = (
        SimulatedModelClient([with_usage(APPROVED, "evaluator")] * len(branch_ids))
        if has_evaluator
        else None
    )
    result = LinguagemSimplesGraph.run(
        DOCUMENT,
        config=config,
        clients=ModelClients(analyzer=analyzer, simplifier=simplifier, evaluator=evaluator),
    )

    assert tuple(branch.branch_id for branch in result.branches) == branch_ids
    assert result.execution_status == ExecutionStatus.COMPLETED
    verdict = QualityVerdict.APPROVED if has_evaluator else QualityVerdict.NOT_EVALUATED
    reason = TerminationReason.APPROVAL if has_evaluator else TerminationReason.NO_EVALUATION
    assert result.termination_reason == reason
    calls = int(has_analyzer) + len(branch_ids) * (1 + int(has_evaluator))
    assert result.usage.llm_calls == calls
    assert result.usage.input_tokens == 2 * calls
    assert result.usage.output_tokens == 3 * calls
    assert result.usage.total_tokens == 5 * calls

    analysis_prefix = ""
    if analyzer is not None:
        assert result.analysis_call_id is not None
        assert result.analysis_request_id == "request-analyzer"
        assert result.analysis_finish_reason == "stop"
        assert result.analysis is not None
        assert result.analysis.must_keep == ["prazo de cinco dias"]
        assert len(analyzer.calls) == 1
        system, user = analyzer.calls[0]
        assert isinstance(system, SystemMessage) and system.content == PROMPTS["analyzer"]
        assert isinstance(user, HumanMessage) and user.content == DOCUMENT.text
        analysis_json = json.dumps(result.analysis.model_dump(mode="json"), ensure_ascii=False)
        analysis_prefix = f"Análise do texto original: {analysis_json}\n"
    else:
        assert result.analysis is None
        assert result.analysis_call_id is None
        assert result.analysis_request_id is None
        assert result.analysis_finish_reason is None

    expected_requests = []
    for branch in result.branches:
        assert branch.execution_status == ExecutionStatus.COMPLETED
        assert branch.quality_verdict == verdict
        assert branch.termination_reason == reason
        assert branch.final_text == SIMPLIFIED
        attempt, = branch.attempts
        assert attempt.attempt_number == 1
        assert attempt.execution_status == ExecutionStatus.COMPLETED
        assert attempt.quality_verdict == verdict
        assert attempt.termination_reason == reason
        assert attempt.simplification_request_id == "request-simplifier"
        assert attempt.usage.llm_calls == 1 + int(has_evaluator)
        assert (attempt.evaluation_call_id is not None) == has_evaluator
        assert (attempt.evaluation is not None) == has_evaluator
        assert attempt.evaluation_request_id == ("request-evaluator" if has_evaluator else None)
        branch_config = config.branch(branch.branch_id)
        expected_requests.append(
            f"{analysis_prefix}Público-alvo: {branch_config.target_audience.value}\n"
            f"Intensidade da simplificação: {branch_config.intensity.value}\n"
            f"Texto original: {DOCUMENT.text}"
        )

    def captured_requests(client: SimulatedModelClient, role: str) -> list[str]:
        requests = []
        for system, user in client.calls:
            assert isinstance(system, SystemMessage) and system.content == PROMPTS[role]
            assert isinstance(user, HumanMessage) and isinstance(user.content, str)
            requests.append(user.content.strip())
        return sorted(requests)

    assert captured_requests(simplifier, "simplifier") == sorted(expected_requests)
    if evaluator is not None:
        assert captured_requests(evaluator, "evaluator") == sorted(
            f"{request}\nTexto simplificado: {SIMPLIFIED}" for request in expected_requests
        )


def test_revisions_without_analyzer_keep_numbering_and_feedback(tmp_path: Path) -> None:
    config = make_config(
        tmp_path, (BranchId.MODERATE,), analyzer_enabled=False, max_revisions=3,
    )
    drafts = ["Primeira versão.", "Segunda versão.", "Terceira versão."]
    simplifier = SimulatedModelClient(drafts)
    evaluator = SimulatedModelClient([REJECTED] * len(drafts))
    result = LinguagemSimplesGraph.run(
        DOCUMENT,
        config=config,
        clients=ModelClients(analyzer=None, simplifier=simplifier, evaluator=evaluator),
    )

    branch, = result.branches
    assert result.termination_reason == branch.termination_reason == TerminationReason.REVISION_LIMIT
    assert branch.quality_verdict == QualityVerdict.REJECTED
    assert branch.final_text == drafts[-1]
    assert [attempt.attempt_number for attempt in branch.attempts] == [1, 2, 3]
    assert [attempt.termination_reason for attempt in branch.attempts] == [
        None, None, TerminationReason.REVISION_LIMIT,
    ]
    assert result.usage.llm_calls == 6
    assert len(simplifier.calls) == len(evaluator.calls) == 3
    assert len(simplifier.calls[0]) == 2
    for messages, draft in zip(simplifier.calls[1:], drafts[:-1], strict=True):
        _, request, previous, feedback = messages
        assert "Análise do texto original" not in request.content
        assert isinstance(previous, AIMessage) and draft in previous.content
        assert isinstance(feedback, HumanMessage) and "Use palavras mais comuns." in feedback.content


@pytest.mark.parametrize(
    ("bad_response", "reason"),
    [
        ("   ", TerminationReason.INVALID_RESPONSE),
        (TransientError("Provider indisponível."), TerminationReason.TECHNICAL_ERROR),
    ],
)
def test_without_evaluator_reports_simplifier_failure(tmp_path, bad_response, reason) -> None:
    config = make_config(tmp_path, (BranchId.SIMPLE, BranchId.MODERATE), type="singleagent")
    simplifier = SimulatedModelClient(script=[bad_response, with_usage(SIMPLIFIED, "simplifier")])
    result = LinguagemSimplesGraph.run(
        DOCUMENT,
        config=config,
        clients=ModelClients(analyzer=None, simplifier=simplifier, evaluator=None),
    )

    assert result.execution_status == ExecutionStatus.PARTIAL
    assert result.termination_reason == reason
    assert result.usage.llm_calls == len(simplifier.calls) == 2
    assert result.usage.total_tokens is None
    failed, = [branch for branch in result.branches if branch.execution_status == ExecutionStatus.FAILED]
    attempt, = failed.attempts
    assert failed.final_text is None
    assert failed.termination_reason == attempt.termination_reason == reason
    assert attempt.execution_status == ExecutionStatus.FAILED
    assert attempt.error_message
    assert attempt.evaluation_call_id is None
    assert all(branch.quality_verdict == QualityVerdict.NOT_EVALUATED for branch in result.branches)
    completed, = [branch for branch in result.branches if branch.execution_status == ExecutionStatus.COMPLETED]
    assert completed.termination_reason == TerminationReason.NO_EVALUATION


@pytest.mark.parametrize(
    ("analysis", "status", "reason"),
    [
        ('{"blocked":true,"block_reason":"Conteúdo bloqueado."}',
         ExecutionStatus.COMPLETED, TerminationReason.CONTENT_POLICY),
        ("resposta inválida", ExecutionStatus.FAILED, TerminationReason.INVALID_RESPONSE),
    ],
)
def test_active_analyzer_still_gates_subset(tmp_path, analysis, status, reason) -> None:
    config = make_config(tmp_path, (BranchId.AGGRESSIVE,), evaluator_enabled=False)
    analyzer = SimulatedModelClient([analysis])
    simplifier = SimulatedModelClient()
    result = LinguagemSimplesGraph.run(
        DOCUMENT,
        config=config,
        clients=ModelClients(analyzer=analyzer, simplifier=simplifier, evaluator=None),
    )

    assert result.analysis_call_id is not None
    assert result.execution_status == status
    assert result.termination_reason == reason
    assert result.usage.llm_calls == len(analyzer.calls) == 1
    assert not simplifier.calls
    branch, = result.branches
    assert branch.branch_id == BranchId.AGGRESSIVE
    assert branch.quality_verdict == QualityVerdict.NOT_EVALUATED
    assert branch.termination_reason == reason
    assert not branch.attempts


@pytest.mark.parametrize("missing_role", ["analyzer", "evaluator"])
def test_enabled_role_requires_client_before_any_call(tmp_path, missing_role) -> None:
    config = make_config(tmp_path, (BranchId.MODERATE,))
    analyzer = SimulatedModelClient([ANALYSIS])
    simplifier = SimulatedModelClient([SIMPLIFIED])
    evaluator = SimulatedModelClient([APPROVED])
    clients = ModelClients(
        analyzer=None if missing_role == "analyzer" else analyzer,
        simplifier=simplifier,
        evaluator=None if missing_role == "evaluator" else evaluator,
    )

    with pytest.raises(ConfigurationError, match=missing_role):
        LinguagemSimplesGraph.run(DOCUMENT, config=config, clients=clients)

    assert not analyzer.calls and not simplifier.calls and not evaluator.calls
