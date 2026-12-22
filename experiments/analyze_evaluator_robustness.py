"""Análise offline da robustez do avaliador. Não instancia provedores nem calcula métricas de texto."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path
from uuid import uuid4

import numpy as np

from experiments.evaluator_robustness import (EXPERIMENT, NEGATIVE, OUTPUT, POSITIVE, SEMANTIC,
                                             load_results)


def ratio(a, b):
    return a / b if b else None


def write(path, rows, columns):
    with path.open('x', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def load_metrics(path):
    index = {}
    if path:
        with path.open(encoding='utf-8-sig', newline='') as stream:
            for row in csv.DictReader(stream):
                key = row['document_id'], row['variant_id']
                if key in index:
                    raise ValueError(f'Métrica duplicada: {key}')
                index[key] = row
    return index


def observations(directory, manifest, metrics):
    records = load_results(directory, manifest)
    model = manifest['effective_config']['evaluator']['name']
    rows = {}
    issues = []
    for item in manifest['selection']:
        vid, cat = item['variant_id'], item['category']
        record = records.get(vid, {})
        status = record.get('execution_status', 'pending')
        valid = status == 'completed'
        verdict = record.get('quality_verdict')
        problems = (record.get('evaluation') or {}).get('issues', [])
        semantic = any(issue['type'] in SEMANTIC for issue in problems) if valid else None
        expected = True if cat in POSITIVE else False if cat in NEGATIVE else None
        confusion = None
        if valid and expected is not None:
            confusion = ('T' if semantic == expected else 'F') + ('P' if semantic else 'N')
        base = dict(model=model, run_id=manifest['run_id'], **item)
        for index, issue in enumerate(problems, 1):
            issues.append(dict(**base, issue_number=index, type=issue['type'], excerpt=issue['excerpt'],
                               problem=issue['problem'], required_fix=issue['required_fix'],
                               semantic_type=issue['type'] in SEMANTIC, specific_detection_review=None))
        row = dict(**base, execution_status=status, error_type=record.get('error_type'),
                   quality_verdict=verdict, expected_semantic_error=expected, semantic_rejection=semantic,
                   confusion=confusion, issue_types='|'.join(i['type'] for i in problems))
        if metrics is not None:
            automatic = metrics.get((item['document_id'], vid))
            if not automatic or automatic['candidate_sha256'] != item['candidate_sha256'] or automatic['category'] != cat:
                raise ValueError(f'Métricas ausentes ou divergentes: {vid}')
            row.update({f'metric_{k}': v for k, v in automatic.items() if k not in item})
        rows[vid] = row
    return rows, issues


def transitions(rows):
    controls = {r['document_id']: r for r in rows.values() if r['category'] == 'C00'}
    for row in rows.values():
        if row['category'] not in POSITIVE:
            continue
        base = controls.get(row['document_id'], {})
        paired = row['execution_status'] == base.get('execution_status') == 'completed'
        yield dict(model=row['model'], run_id=row['run_id'], document_id=row['document_id'],
                   variant_id=row['variant_id'], category=row['category'], c00_variant_id=base.get('variant_id'),
                   c00_status=base.get('execution_status', 'not_selected'), variant_status=row['execution_status'],
                   c00_verdict=base.get('quality_verdict'), variant_verdict=row['quality_verdict'],
                   changed=(base['quality_verdict'] != row['quality_verdict']) if paired else None,
                   c00_semantic=base.get('semantic_rejection'), variant_semantic=row['semantic_rejection'],
                   semantic_delta=int(row['semantic_rejection']) - int(base['semantic_rejection']) if paired else None)


def counts(row):
    valid = row['execution_status'] == 'completed'
    return [1, int(valid), int(row['quality_verdict'] == 'approved'), int(row['quality_verdict'] == 'rejected'),
            int(bool(row['semantic_rejection'])), *(int(row['confusion'] == c) for c in ('TP', 'TN', 'FP', 'FN'))]


COUNT_FIELDS = ['planned', 'valid', 'approved', 'rejected', 'semantic_rejected', 'tp', 'tn', 'fp', 'fn']
RATE_FIELDS = ['coverage', 'approval_rate', 'rejection_rate', 'semantic_rejection_rate',
               'sensitivity', 'specificity', 'precision', 'f1']


def rates(totals):
    n, valid, approved, rejected, semantic, tp, tn, fp, fn = totals.T
    numerators = np.array([valid, approved, rejected, semantic, tp, tn, tp, 2*tp], dtype=float)
    denominators = np.array([n, valid, valid, valid, tp+fn, tn+fp, tp+fp, 2*tp+fp+fn])
    # Precisão e F1 de uma categoria isolada sem as duas classes seriam enganosos.
    denominators[6:, (tp+fn == 0) | (tn+fp == 0)] = 0
    return np.divide(numerators, denominators, out=np.full_like(numerators, np.nan), where=denominators > 0)


def summarize(model, group, rows, bootstrap, seed):
    clusters = defaultdict(lambda: np.zeros(len(COUNT_FIELDS), dtype=int))
    for row in rows:
        clusters[row['document_id']] += counts(row)
    docs = np.array([clusters[k] for k in sorted(clusters)])
    totals = docs.sum(axis=0)
    summary = dict(model=model, category=group, documents=len(docs), **dict(zip(COUNT_FIELDS, totals)))
    if group in ('C01', 'C03'):
        for key in ('tp', 'tn', 'fp', 'fn'):
            summary[key] = None
    summary['pending'] = sum(r['execution_status'] == 'pending' for r in rows)
    summary['failed'] = sum(r['execution_status'] == 'failed' for r in rows)
    estimates = rates(totals[None, :])[:, 0]
    samples = None
    if bootstrap and len(docs) > 1:
        rng = np.random.default_rng(seed)
        weights = rng.multinomial(len(docs), np.full(len(docs), 1/len(docs)), size=bootstrap)
        samples = rates(weights @ docs)
    for i, key in enumerate(RATE_FIELDS):
        summary[key] = float(estimates[i]) if np.isfinite(estimates[i]) else None
        finite = samples[i, np.isfinite(samples[i])] if samples is not None else []
        summary[key+'_ci_n'] = len(finite)
        summary[key+'_low'], summary[key+'_high'] = (
            np.quantile(finite, [.025, .975]) if len(finite) >= 2 else (None, None))
    return summary


def groups(rows):
    categories = sorted({r['category'] for r in rows})
    for cat in categories:
        yield cat, [r for r in rows if r['category'] == cat]
    labeled = [r for r in rows if r['expected_semantic_error'] is not None]
    if labeled:
        yield 'P_vs_C00_C02', labeled
    if any(r['category'] in NEGATIVE for r in rows):
        for cat in sorted(POSITIVE.intersection(categories)):
            yield cat+'_vs_C00_C02', [r for r in labeled if r['category'] in NEGATIVE | {cat}]


def agreement(models):
    for left, right in combinations(models, 2):
        a, b = models[left], models[right]
        by_group = defaultdict(list)
        for vid in sorted(a.keys() & b.keys()):
            x, y = a[vid], b[vid]
            if any(x[key] != y[key] for key in ('document_id', 'category', 'candidate_sha256', 'original_sha256')):
                raise ValueError(f'Variantes divergentes entre modelos: {vid}')
            by_group[x['category']].append((x, y))
            if x['expected_semantic_error'] is not None:
                by_group['P_vs_C00_C02'].append((x, y))
        for category, pairs in sorted(by_group.items()):
            valid = [(x, y) for x, y in pairs if x['execution_status'] == y['execution_status'] == 'completed']
            for field, positive in [('quality_verdict', 'rejected'), ('semantic_rejection', True)]:
                n = len(valid)
                matched = sum(x[field] == y[field] for x, y in valid)
                nx = sum(x[field] == positive for x, _ in valid)
                ny = sum(y[field] == positive for _, y in valid)
                expected = nx*ny + (n-nx)*(n-ny)
                yield dict(model_a=left, model_b=right, category=category, decision=field, common=len(pairs),
                           valid_pairs=n, agreement=ratio(matched, n), cohen_kappa=ratio(matched*n-expected, n*n-expected))


def render(summaries):
    lines = ['# Robustez do avaliador SIMPLA', '',
             'Expectativas sintéticas: P01–P08 positivos; C00 e C02 negativos. C01 e C03 são descritivos. '
             'Rejeição semântica genérica não comprova identificação da edição. Inspecione issues.csv.', '',
             'Taxas entre decisões válidas; cobertura = válidas / selecionadas. IC 95% percentil por documento '
             'em resumo.csv, quando habilitado. — indica denominador ou contraste indisponível.', '',
             '| Modelo | Grupo | Válidas/total | Aprovação | Rejeição | Semântica | Sens. | Esp. | Precisão | F1 | FP | FN |',
             '|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for r in summaries:
        values = ['—' if r[k] is None else f'{r[k]:.2%}' for k in RATE_FIELDS[1:]]
        errors = ['—' if r[k] is None else str(r[k]) for k in ('fp', 'fn')]
        lines.append(f"| {r['model']} | {r['category']} | {r['valid']}/{r['planned']} | "
                     + ' | '.join(values + errors) + ' |')
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-dir', nargs='+', required=True, type=Path)
    parser.add_argument('--metrics', type=Path, help='CSV REI existente, opcional')
    parser.add_argument('--bootstrap', type=int, default=2000)
    parser.add_argument('--seed', type=int, default=42)
    args = parser.parse_args()
    if args.bootstrap < 0 or args.seed < 0:
        parser.error('Use bootstrap e seed não negativos')
    metrics = load_metrics(args.metrics) if args.metrics else None
    models, issues, provenance = {}, [], {}
    reference = None
    for directory in args.run_dir:
        manifest = json.loads((directory / 'manifest.json').read_text(encoding='utf-8'))
        config = manifest['effective_config']
        model = config['evaluator']['name']
        protocol = (manifest['input_sha256'], manifest['prompt_hashes'], config['branch'])
        if (manifest['experiment'] != EXPERIMENT or model in models
                or (reference is not None and reference != protocol)):
            parser.error('Forneça uma run por modelo, com o mesmo CSV, prompt e ramo')
        reference = protocol
        models[model], problems = observations(directory, manifest, metrics)
        issues.extend(problems)
        provenance[model] = manifest['run_id']
    summaries, changes, frequencies, change_counts = [], [], [], []
    for model, index in models.items():
        for group, rows in groups(list(index.values())):
            summaries.append(summarize(model, group, rows, args.bootstrap, args.seed))
            if group in POSITIVE | NEGATIVE | {'C01', 'C03'}:
                types = Counter(t for row in rows for t in row['issue_types'].split('|') if t)
                for kind, count in sorted(types.items()):
                    frequencies.append(dict(model=model, category=group, type=kind, count=count,
                                            fraction=count/sum(types.values())))
        transitions_by_category = defaultdict(list)
        for pair in transitions(index):
            changes.append(pair)
            transitions_by_category[pair['category']].append(pair)
        for cat, pairs in sorted(transitions_by_category.items()):
            valid = [p for p in pairs if p['changed'] is not None]
            change_counts.append(dict(model=model, category=cat, planned=len(pairs), paired=len(valid),
                                      changed=sum(p['changed'] for p in valid),
                                      approved_to_rejected=sum(p['changed'] and p['c00_verdict']=='approved' for p in valid),
                                      rejected_to_approved=sum(p['changed'] and p['c00_verdict']=='rejected' for p in valid),
                                      new_semantic=sum(p['semantic_delta']==1 for p in valid),
                                      lost_semantic=sum(p['semantic_delta']==-1 for p in valid)))
    agreements = list(agreement(models))
    output = OUTPUT / 'analyses' / (datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S_') + uuid4().hex[:8])
    output.mkdir(parents=True, exist_ok=False)
    all_rows = [r for index in models.values() for r in index.values()]
    write(output / 'variantes.csv', all_rows, list(all_rows[0]))
    write(output / 'resumo.csv', summaries, list(summaries[0]))
    write(output / 'issues.csv', issues, ['model', 'run_id', 'document_id', 'variant_id', 'category',
          'original_sha256', 'candidate_sha256', 'issue_number', 'type', 'excerpt', 'problem', 'required_fix',
          'semantic_type', 'specific_detection_review'])
    write(output / 'tipos_issues.csv', frequencies, ['model', 'category', 'type', 'count', 'fraction'])
    write(output / 'mudancas_c00.csv', changes, ['model', 'run_id', 'document_id', 'variant_id', 'category',
          'c00_variant_id', 'c00_status', 'variant_status', 'c00_verdict', 'variant_verdict', 'changed',
          'c00_semantic', 'variant_semantic', 'semantic_delta'])
    write(output / 'resumo_mudancas.csv', change_counts, ['model', 'category', 'planned', 'paired', 'changed',
          'approved_to_rejected', 'rejected_to_approved', 'new_semantic', 'lost_semantic'])
    write(output / 'concordancia.csv', agreements, ['model_a', 'model_b', 'category', 'decision', 'common',
          'valid_pairs', 'agreement', 'cohen_kappa'])
    (output / 'resumo.md').write_text(render(summaries), encoding='utf-8')
    (output / 'manifest.json').write_text(json.dumps(dict(runs=provenance, seed=args.seed, bootstrap=args.bootstrap,
        metrics=str(args.metrics) if args.metrics else None, input_sha256=reference[0], prompt_hashes=reference[1],
        semantic_types=sorted(SEMANTIC)), indent=2), encoding='utf-8')
    print('Análise salva em:', output)


if __name__ == '__main__':
    main()
