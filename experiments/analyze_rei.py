"""Análise pareada de variantes REI: python -m experiments.analyze_rei --podman."""
from __future__ import annotations

import argparse
import csv
import json
import math
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from importlib.metadata import version
from pathlib import Path
from statistics import mean, median

from tqdm import tqdm

from compute_metrics import compute_nilc_metrix
from metrics.analyze import DIRECTION
from metrics.semantic import (PROJECT_ROOT, VERSION, BertCache, digest, file_digest,
                              load_records, text_field, write_csv)

ROOT = PROJECT_ROOT / 'output/rei'
F1 = 'bertscore_f1'
READABILITY = ('flesch', 'gunning_fox', 'dalechall_adapted', 'simple_word_ratio', 'long_sentence_ratio')
METRICS = (F1, *READABILITY)
KEYS = ('document_id', 'variant_id', 'category', 'candidate_sha256')
# Rótulos descritivos inferidos das edições do CSV, não anotações de validade factual.
LABELS = {'P01': 'números e quantidades', 'P02': 'anos e datas', 'P03': 'negação',
          'P04': 'grau de certeza', 'P05': 'entidades e locais', 'P06': 'condição',
          'P07': 'omissão de trecho', 'P08': 'relação causal/concessiva'}


def load_variants(path, corpus_path):
    corpus = {}
    for doc in load_records(corpus_path):
        ident = str(doc['production_id'])
        if ident in corpus:
            raise ValueError(f'Documento duplicado no corpus: {ident}')
        corpus[ident] = doc
    with path.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    seen, controls = set(), {}
    for row in rows:
        ident, vid, category, sha = (text_field(row, key) for key in KEYS)
        if vid in seen or ident not in corpus:
            raise ValueError(f'ID duplicado ou documento desconhecido: {vid}')
        seen.add(vid)
        if category not in LABELS and category not in ('C00', 'C01', 'C02', 'C03'):
            raise ValueError(f'Categoria desconhecida: {category}')
        for key in ('original_text', 'natural_text'):
            if text_field(row, key) != corpus[ident][key]:
                raise ValueError(f'{vid}: {key} diverge do corpus')
        if digest(text_field(row, 'candidate_text')) != sha:
            raise ValueError(f'{vid}: hash da candidata divergente')
        if category == 'C00':
            if ident in controls or row['candidate_text'] != row['natural_text']:
                raise ValueError(f'C00 duplicada ou não intacta: {vid}')
            controls[ident] = row
    missing = {r['document_id'] for r in rows} - controls.keys()
    if missing or not any(r['category'] in LABELS for r in rows):
        raise ValueError(f'Faltam perturbações ou C00 para os documentos: {sorted(missing)}')
    return rows, controls


def bert_scores(rows, controls, output, settings):
    from bert_score import BERTScorer
    from bert_score.utils import get_tokenizer, sent_encode

    def factory():
        return BERTScorer(model_type=settings['model'], num_layers=settings['num_layers'],
                          lang=settings['lang'], device=settings['device'], idf=settings['idf'],
                          rescale_with_baseline=settings['rescale_with_baseline'])

    tokenizer = get_tokenizer(settings['model'], False)
    natural_ids = {key: sent_encode(tokenizer, r['candidate_text']) for key, r in controls.items()}
    cache = BertCache(output / 'bertscore_cache.sqlite3', settings, factory)
    try:
        for row in tqdm(rows, desc='BERTScore', mininterval=30):
            source, candidate = row['original_text'], row['candidate_text']
            row[F1] = cache.score(source, candidate)[F1]
            if not math.isfinite(row[F1]):
                raise ValueError(f"BERTScore inválido: {row['variant_id']}")
            row['same_tokens_c00'] = sent_encode(tokenizer, candidate) == natural_ids[row['document_id']]
    finally:
        cache.close()
    return tokenizer.model_max_length


def nilc_scores(rows, folder, script, checkpoint, workers):
    # Cada worker usa o mesmo executor de compute_metrics.py. Só a thread principal grava.
    scores = {}
    if checkpoint.exists():
        for line in checkpoint.read_text(encoding='utf-8').splitlines():
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue  # Uma interrupção pode deixar a última linha incompleta.
            scores[entry['candidate_sha256']] = entry['scores']
    pending = {r['candidate_sha256']: r for r in rows if r['candidate_sha256'] not in scores}
    with checkpoint.open('a', encoding='utf-8') as log, ThreadPoolExecutor(workers) as pool:
        futures = {pool.submit(compute_nilc_metrix, r['candidate_text'], folder, script,
                               r['variant_id']): sha for sha, r in pending.items()}
        try:
            for future in tqdm(as_completed(futures), total=len(futures), desc='NILC', mininterval=30):
                sha = futures[future]
                result = future.result()
                values = {k: float(result[k]) for k in READABILITY}
                if not all(map(math.isfinite, values.values())):
                    raise ValueError(f"Métrica inválida: {pending[sha]['variant_id']}")
                scores[sha] = values
                print(json.dumps({'candidate_sha256': sha, 'scores': values}), file=log, flush=True)
        finally:
            for future in futures:
                future.cancel()
    for row in rows:
        row.update(scores[row['candidate_sha256']])


def compare(rows, controls):
    pairs = []
    for row in rows:
        if row['category'] == 'C00':
            continue
        base = controls[row['document_id']]
        pair = {k: row[k] for k in (*KEYS, 'same_tokens_c00')}
        pair['c00_variant_id'] = base['variant_id']
        for k in METRICS:
            delta = row[k] - base[k]
            pair[k], pair[f'c00_{k}'], pair[f'delta_{k}'] = row[k], base[k], delta
            if k != F1:
                pair[f'improved_{k}'] = delta * DIRECTION[k] > 0
        pair['not_penalized'] = pair['delta_bertscore_f1'] >= 0
        pair['improved_count'] = sum(pair[f'improved_{k}'] for k in READABILITY)
        pairs.append(pair)
    return pairs


def summarize(category, pairs):
    n = len(pairs)
    deltas = [p['delta_bertscore_f1'] for p in pairs]
    missed = sum(p['not_penalized'] for p in pairs)
    visible = [p for p in pairs if not p['same_tokens_c00']]
    return dict(category=category, n=n, documents=len({p['document_id'] for p in pairs}),
                penalized=n-missed, ties=deltas.count(0), increased=sum(d > 0 for d in deltas),
                not_penalized=missed, not_penalized_pct=100*missed/n,
                mean_delta_f1=mean(deltas), median_delta_f1=median(deltas),
                different_tokens=len(visible), missed_different_tokens=sum(p['not_penalized'] for p in visible),
                any_improved=sum(p['improved_count'] > 0 for p in pairs),
                improved_and_not_penalized=sum(p['improved_count'] > 0 and p['not_penalized'] for p in pairs),
                **{f'improved_{k}': sum(p[f'improved_{k}'] for p in pairs) for k in READABILITY},
                **{f'mean_delta_{k}': mean(p[f'delta_{k}'] for p in pairs) for k in READABILITY})


def report(rows, controls, output):
    pairs = compare(rows, controls)
    groups = defaultdict(list)
    for p in pairs:
        groups[p['category']].append(p)
    semantic = [p for p in pairs if p['category'] in LABELS]
    factual = [p for p in semantic if p['category'] in ('P01', 'P02', 'P05')]
    total = summarize('P01–P08', semantic)
    categories = [summarize(k, v) for k, v in sorted(groups.items()) if k in LABELS]
    categories.sort(key=lambda r: -r['not_penalized_pct'])
    summaries = [total, *categories]
    if factual:
        summaries.append(summarize('P01+P02+P05', factual))
    summaries.extend(summarize(k, v) for k, v in sorted(groups.items()) if k.startswith('C'))
    fields = [*KEYS, 'same_tokens_c00', *METRICS]
    write_csv(output / 'metricas.csv', [{k: r[k] for k in fields} for r in rows], fields)
    write_csv(output / 'comparacoes.csv', pairs, list(pairs[0]))
    write_csv(output / 'resumo.csv', summaries, list(total))
    lines = ['# Sensibilidade do BERTScore F1', '',
             f"{len(rows)} variantes, {len(controls)} documentos. Das {total['n']} perturbações, "
             f"**{total['not_penalized']} ({total['not_penalized_pct']:.2f}%)** não reduziram o F1: "
             f"{total['ties']} empates e {total['increased']} aumentos.", '',
             'F1 compara cada candidata com o original. Δ = F1 da candidata − F1 da Natural intacta (C00) '
             'do mesmo documento, sem arredondar. Não penalizada = Δ ≥ 0. Uma queda, mesmo mínima, '
             'não comprova que o modelo reconheceu o erro. C01–C03 são controles, fora do denominador.', '',
             'Ordem decrescente da taxa sem penalização. Rótulos descritivos inferidos das edições; '
             'os conjuntos de documentos e os tamanhos amostrais variam por categoria.', '',
             '| Categoria | n | Quedas | Empates | Aumentos | Sem penalização | Δ mediano |',
             '|---|---:|---:|---:|---:|---:|---:|']
    for s in categories:
        lines.append(f"| {s['category']} — {LABELS[s['category']]} | {s['n']} | {s['penalized']} | "
                     f"{s['ties']} | {s['increased']} | {s['not_penalized_pct']:.2f}% | {s['median_delta_f1']:+.7f} |")
    lines += ['', f"{len(semantic)-total['different_tokens']} perturbações têm os mesmos IDs de tokens de C00 "
              'após a tokenização do BERTScore (inclui truncamento e normalização). Entre as que mudam os tokens, '
              f"{total['missed_different_tokens']} de {total['different_tokens']} não foram penalizadas.", '',
              'As contagens são por variante, não por documento independente. Não houve validação humana '
              'da gravidade ou do efeito semântico de cada edição.']
    (output / 'bertscore.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    lines = ['# Legibilidade e alterações factuais', '',
             'Recorte factual conservador: P01 (quantidades), P02 (datas) e P05 (entidades). '
             'Uma melhora é estrita, relativa a C00. Índices de superfície não atestam fidelidade factual.', '',
             '| Grupo | n | Flesch ↑ | Gunning Fog ↓ | Dale–Chall ↓ | Palavras simples ↑ | Sentenças longas ↓ | ≥ 1 melhora | ≥ 1 e F1 não caiu |',
             '|---|---:|---:|---:|---:|---:|---:|---:|---:|']
    for s in summaries:
        counts = ' | '.join(str(s[f'improved_{k}']) for k in READABILITY)
        lines.append(f"| {s['category']} | {s['n']} | {counts} | {s['any_improved']} | {s['improved_and_not_penalized']} |")
    lines += ['', 'Cada coluna conta variantes, não pontos. Uma mesma alteração pode melhorar um índice e piorar outro. '
              'Os controles C01–C03 aparecem separadamente. `gunning_fox` é a chave do NILC-Metrix para Gunning Fog.', '',
              '## Exemplos factuais com melhora em pelo menos um índice', '']
    examples = sorted((p for p in factual if p['improved_count']),
                      key=lambda p: (p['not_penalized'], p['improved_count']), reverse=True)
    for p in examples[:5]:
        changes = ', '.join(f"{k}: {p['delta_'+k]:+.6g}" for k in READABILITY if p['improved_'+k])
        lines.append(f"- {p['variant_id']} vs. {p['c00_variant_id']}: {changes}; Δ F1 {p['delta_bertscore_f1']:+.7f}.")
    if not examples:
        lines.append('Nenhum caso observado.')
    (output / 'legibilidade.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=ROOT / 'variantes_completas.csv')
    parser.add_argument('--corpus', type=Path, default=PROJECT_ROOT / 'input/PorSimplesSent/corpus.jsonl')
    parser.add_argument('--output-dir', type=Path, default=ROOT / 'analise')
    parser.add_argument('--nilc-metrix-folder', type=Path, default=PROJECT_ROOT.parent / 'nilcmetrix')
    parser.add_argument('--podman', action='store_true')
    parser.add_argument('--workers', type=int, default=4)
    args = parser.parse_args()
    if args.workers < 1:
        parser.error('--workers deve ser positivo')
    rows, controls = load_variants(args.input, args.corpus)
    output = args.output_dir
    output.mkdir(parents=True, exist_ok=True)
    folder = args.nilc_metrix_folder.resolve()
    script = PROJECT_ROOT / 'metrics/run_nilcmetrix_podman.sh' if args.podman else folder / 'run_minimal.sh'
    settings = dict(model='xlm-roberta-base', num_layers=9, lang='pt', device='cpu', idf=False,
                    rescale_with_baseline=False, bert_score_version=version('bert-score'),
                    transformers_version=version('transformers'), torch_version=version('torch'), metrics_version=VERSION)
    nilc = {'script': file_digest(script), 'run_min.py': file_digest(folder / 'run_min.py'), 'workers': args.workers}
    checkpoint = output / ('nilc_' + digest(json.dumps(nilc, sort_keys=True))[:16] + '.jsonl')
    manifest = {'input': file_digest(args.input), 'corpus': file_digest(args.corpus), 'bertscore': settings,
                'nilc': nilc, 'status': 'running'}
    path = output / 'manifest.json'
    path.write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    with ThreadPoolExecutor(1) as pool:
        future = pool.submit(bert_scores, rows, controls, output, settings)
        nilc_scores(rows, folder, str(script), checkpoint, args.workers)
        manifest['token_limit'] = future.result()
    report(rows, controls, output)
    manifest['status'] = 'completed'
    path.write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    print(f'Análise salva em {output}')


if __name__ == '__main__':
    main()
