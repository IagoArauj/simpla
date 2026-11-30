import csv
import hashlib
import json

import pytest

from metrics import analysis_plots, analyze, paired
from metrics.analysis_data import load_analysis_data
from metrics.execution_report import write_execution_report
from metrics.paired_data import load_paired_data


def _digest(content):
    return hashlib.sha256(content.encode()).hexdigest()


def _jsonl(path, rows):
    path.write_text(''.join(json.dumps(row) + '\n' for row in rows), encoding='utf-8')


def _csv_rows(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


@pytest.fixture
def manifest_corpus(tmp_path):
    corpus = tmp_path / 'corpus.jsonl'
    _jsonl(corpus, [{'production_id': f'd{i}', 'original_text': f'Texto original {i}.'}
                    for i in range(6)])
    _jsonl(tmp_path / 'metrics.jsonl', [{'production_id': f'd{i}', 'status': 'success',
                                        'original': {'flesch': i + 1}} for i in range(6)])
    return corpus


def _run(corpus, name, configured, scores, *, single=False, evaluator=False, failed=False,
         top_level_type=False):
    directory = corpus.parent / name
    directory.mkdir()
    corpus_hash = hashlib.sha256(corpus.read_bytes()).hexdigest()
    workflow = {'branches': [{'branch_id': level} for level in configured]}
    marker = {}
    if single:
        if top_level_type:
            marker['workflow'] = {'type': 'singleagent'}
        else:
            workflow['type'] = 'singleagent'
    else:
        workflow.update(type='multiagent', analyzer_enabled=False, evaluator_enabled=evaluator)
    filename = 'run-outputs.jsonl'
    manifest = {'manifest_version': '1.0', 'run_id': name, 'corpus_hash': corpus_hash, **marker,
                'effective_config': {'workflow': workflow, 'models': {'simplifier': {'name': 'model'}},
                                     'execution': {'results_filename': filename},
                                     'corpus': {'path': str(corpus), 'id_field': 'production_id',
                                                'text_field': 'original_text'}}}
    (directory / 'manifest.json').write_text(json.dumps(manifest), encoding='utf-8')
    status = 'failed' if failed else 'completed'
    reason = 'invalid_response' if failed else 'approval' if evaluator else 'no_evaluation'
    verdict = 'approved' if evaluator and not failed else 'not_evaluated'
    results, nilc, semantic = [], [], []
    for i in range(6):
        original = f'Texto original {i}.'
        ident = {'run_id': name, 'document_id': f'd{i}', 'content_hash': _digest(original)}
        branches = []
        metric = {**ident, 'status': 'partial'}
        for level, score in scores.items():
            candidate = None if failed else f'{name}: {level}, {i}.'
            branches.append({**ident, 'branch_id': level, 'final_text': candidate, 'attempts': [],
                             'execution_status': status, 'termination_reason': reason,
                             'quality_verdict': verdict})
            if score is not None:
                metric[f'{level}_simplification'] = {'flesch': i + score}
                semantic.append({'run_id': name, 'document_id': f'd{i}', 'branch_id': level,
                                 'metrics_version': '1.0', 'corpus_hash': corpus_hash,
                                 'source_hash': ident['content_hash'], 'candidate_hash': _digest(candidate),
                                 'execution_status': status, 'termination_reason': reason,
                                 'quality_verdict': verdict, 'scorer_config': '{"model":"mock"}',
                                 'metric_status': 'success', 'bertscore_f1': score / 100,
                                 'sari_multi_reference': score})
        results.append({**ident, 'schema_version': '1.0', 'original_text': original,
                        'execution_status': status, 'termination_reason': reason,
                        'analysis': None, 'analysis_call_id': None, 'branches': branches})
        nilc.append(metric)
    _jsonl(directory / filename, results)
    _jsonl(directory / 'metrics.jsonl', nilc)
    if semantic:
        with (directory / 'semantic_metrics.csv').open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=list(semantic[0]))
            writer.writeheader()
            writer.writerows(semantic)
    return directory


def test_regular_report_uses_configured_levels_and_no_evaluation(manifest_corpus, monkeypatch):
    base = _run(manifest_corpus, 'single', ['aggressive', 'simple'], {'simple': 10, 'aggressive': 20}, single=True)
    ablation = _run(manifest_corpus, 'ablation', ['moderate'], {'moderate': 30})
    missing = _run(manifest_corpus, 'missing', ['simple', 'moderate', 'aggressive'], {'simple': 11, 'moderate': 21})
    monkeypatch.setattr(analyze, 'PROJECT_ROOT', manifest_corpus.parent)
    output = analyze.create_analysis([base, ablation, missing], plots=False)

    values = _csv_rows(output / 'values.csv')
    assert {row['version'] for row in values if row['run_id'] == 'single'} == {'simple', 'aggressive'}
    assert {row['version'] for row in values if row['run_id'] == 'ablation'} == {'moderate'}
    assert not any(row['version'] == 'aggressive' and row['run_id'] == 'missing' for row in values)
    friedman = {row['run_id']: row for row in _csv_rows(output / 'friedman.csv') if row['metric'] == 'flesch'}
    assert (friedman['single']['n_versions'], friedman['single']['n_documents'], friedman['single']['status']) == ('3', '6', 'ok')
    assert float(friedman['single']['kendall_w']) == pytest.approx(1)
    assert (friedman['ablation']['n_versions'], friedman['ablation']['status']) == ('2', 'insufficient_versions')
    assert (friedman['missing']['n_versions'], friedman['missing']['n_documents'], friedman['missing']['status']) == ('4', '0', 'insufficient_data')
    assert {(row['version_a'], row['version_b']) for row in _csv_rows(output / 'wilcoxon_holm.csv')} == {
        ('original', 'simple'), ('original', 'aggressive'), ('simple', 'aggressive')}

    docs = _csv_rows(output / 'execution_document_summary.csv')
    assert {row['termination_reason'] for row in docs} == {'no_evaluation'}
    branches = {(row['run_id'], row['branch_id']): row for row in _csv_rows(output / 'execution_branch_summary.csv')}
    assert ('single', 'moderate') not in branches
    assert branches['single', 'simple']['quality_not_evaluated'] == '6'
    assert branches['single', 'simple']['missing'] == '0'
    assert branches['missing', 'aggressive']['missing'] == '6'
    reasons = _csv_rows(output / 'execution_branch_reasons.csv')
    assert any(row['run_id'] == 'single' and row['termination_reason'] == 'no_evaluation'
               and row['n'] == row['known_reasons'] == '6' for row in reasons)
    assert _csv_rows(output / 'execution_failures.csv') == []
    metadata = json.loads((output / 'manifest.json').read_text())['runs']
    assert metadata[0]['workflow']['type'] == 'singleagent'
    assert metadata[1]['workflow']['analyzer_enabled'] is False
    assert metadata[1]['workflow']['evaluator_enabled'] is False
    approved, _ = load_analysis_data([base, ablation], approved_only=True)
    assert set(approved.run_id) == {'corpus'}


def test_trajectory_ticks_and_points_match_each_run(manifest_corpus, tmp_path, monkeypatch):
    base = _run(manifest_corpus, 'single', ['simple', 'aggressive'], {'simple': 10, 'aggressive': 20}, single=True)
    ablation = _run(manifest_corpus, 'ablation', ['moderate'], {'moderate': 30})
    values, _ = load_analysis_data([base, ablation])
    captured = {}

    def capture(fig, directory, name, paths):
        if name.startswith('trajectories_nilc'):
            ax = fig.axes[0]
            captured['ticks'] = [tick.get_text() for tick in ax.get_xticklabels()]
            captured['lines'] = sorted((list(line.get_xdata()), list(line.get_ydata()))
                                       for line in ax.get_lines())
        analysis_plots._pyplot().close(fig)

    monkeypatch.setattr(analysis_plots, '_save', capture)
    analysis_plots.generate_plots(values[values.run_id != 'ablation'], tmp_path)
    assert captured['ticks'] == ['original', 'simple', 'aggressive']
    analysis_plots.generate_plots(values, tmp_path)
    assert captured['ticks'] == ['original', 'simple', 'moderate', 'aggressive']
    assert captured['lines'] == [([0, 1, 3], [3.5, 12.5, 22.5]), ([0, 2], [3.5, 32.5])]


@pytest.mark.parametrize('single', [False, True])
def test_analyzer_disabled_cannot_propagate_failure(manifest_corpus, tmp_path, single):
    run = _run(manifest_corpus, 'failing', ['simple'], {'simple': None}, single=single, failed=True)
    write_execution_report([run], tmp_path)
    summaries = _csv_rows(tmp_path / 'execution_branch_summary.csv')
    assert summaries[0]['own_errors'] == '6'
    assert summaries[0]['propagated_errors'] == '0'
    assert all(row['stage'] != 'analyzer' for row in _csv_rows(tmp_path / 'execution_failures.csv'))


@pytest.mark.parametrize('use_file', [False, True])
def test_paired_versioned_baseline_never_reuses_other_level(manifest_corpus, use_file):
    base = _run(manifest_corpus, 'single', ['simple', 'aggressive'], {'simple': 10, 'aggressive': 30},
                single=True, top_level_type=use_file)
    multi = _run(manifest_corpus, 'multi', ['simple', 'moderate', 'aggressive'],
                 {'simple': 13, 'moderate': 22, 'aggressive': 41})
    source = base / 'run-outputs.jsonl' if use_file else base
    data = load_paired_data([source], [multi], manifest_corpus)
    _, _, single, _, approved, provenance = data
    assert single['model', 'simple', 'd0', 'flesch'] == 10
    assert single['model', 'aggressive', 'd0', 'bertscore_f1'] == .30
    assert not approved
    assert provenance['levels_by_model'] == {'model': ['simple', 'aggressive']}
    assert provenance['single_runs']['model']['workflow']['type'] == 'singleagent'
    summary, pairs, excluded = paired.compare(*data[:5])
    assert {row['level'] for row in summary + pairs + excluded} == {'simple', 'aggressive'}
    assert {(row['level'], row['delta']) for row in pairs if row['metric'] == 'flesch'} == {
        ('simple', 3), ('aggressive', 11)}
    assert not any(row['analysis'] == 'approved_only' for row in pairs)


def test_paired_legacy_reuses_candidate_at_each_configured_level(manifest_corpus):
    multi = _run(manifest_corpus, 'multi', ['simple', 'aggressive'], {'simple': 13, 'aggressive': 41}, evaluator=True)
    legacy = manifest_corpus.with_name('legacy.jsonl')
    row = {'model': 'model', 'production_id': 'd0', 'original_text': 'Texto original 0.',
           'simplified_text': 'Legado', 'status': 'ok', 'finish_reason': 'stop'}
    _jsonl(legacy, [row])
    _jsonl(legacy.with_name('legacy_metrics.jsonl'), [{**row, 'status': 'success',
                                                     'simplified_text_metrics': {'flesch': 10}}])
    data = load_paired_data([legacy], [multi], manifest_corpus)
    assert data[2] == {('model', 'd0', 'flesch'): 10}
    summary, pairs, _ = paired.compare(*data[:5])
    assert {row['level'] for row in summary} == {'simple', 'aggressive'}
    assert {(row['level'], row['single'], row['delta']) for row in pairs} == {
        ('simple', 10, 3), ('aggressive', 10, 31)}


def test_paired_requires_workflow_type_and_omits_disjoint_levels(manifest_corpus, tmp_path):
    base = _run(manifest_corpus, 'single', ['simple'], {'simple': 10}, single=True)
    multi = _run(manifest_corpus, 'multi', ['aggressive'], {'aggressive': 40})
    with pytest.raises(ValueError, match=r'workflow\.type'):
        load_paired_data([multi], [base], manifest_corpus)
    output = paired.create_analysis([base], [multi], manifest_corpus, output_dir=tmp_path / 'paired', plots=False)
    summary = output / 'paired_summary.csv'
    assert _csv_rows(summary) == []
    assert 'n_pairs' in summary.read_text().splitlines()[0].split(',')
    assert _csv_rows(output / 'paired_excluded.csv') == []
