"""REI: uma avaliação independente por variante. Sem --execute, apenas valida."""
from __future__ import annotations

import argparse
import csv
import fcntl
import json
import os
import random
import signal
import time
from collections import Counter
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal
from uuid import UUID, uuid4

import yaml
from pydantic import PositiveInt
from tqdm import tqdm

from config import (ConfigModel, _dependency_versions, _git_metadata, load_effective_config,
                    resolve_project_path, sha256_file)
from core.providers import InvalidResponseError, ModelClientFactory
from core.schemas import ModelRole, QualityVerdict, TokenUsage
from core.simplificacao import _token_usage, format_branch_request, invoke_evaluator
from experiments.evaluator_robustness import (CATEGORIES, EXPERIMENT, IDENTITY, OUTPUT,
                                             POSITIVE, digest, identity, load_results)


class Execution(ConfigModel):
    directory: Path
    workers: PositiveInt = 1
    shuffle_seed: int | None = None


class Settings(ConfigModel):
    schema_version: Literal['1.0']
    experiment: Literal['evaluator_robustness']
    input: Path
    a2_config: Path
    execution: Execution


def select(path, categories, seed, limit, include_c00):
    variants, controls, originals = {}, {}, {}
    with path.open(encoding='utf-8-sig', newline='') as stream:
        for row in csv.DictReader(stream):
            vid, doc, cat = row['variant_id'], row['document_id'], row['category']
            original, candidate = row['original_text'], row['candidate_text']
            if not vid.strip() or not doc.strip() or vid in variants or cat not in CATEGORIES:
                raise ValueError(f'Identidade inválida ou duplicada: {vid}')
            if not original.strip() or not candidate.strip() or digest(candidate) != row['candidate_sha256']:
                raise ValueError(f'Texto ou hash inválido: {vid}')
            row['original_sha256'] = digest(original)
            if originals.setdefault(doc, row['original_sha256']) != row['original_sha256']:
                raise ValueError(f'Original inconsistente: {doc}')
            if cat == 'C00':
                if doc in controls or candidate != row['natural_text']:
                    raise ValueError(f'C00 inválida ou duplicada: {doc}')
                controls[doc] = vid
            variants[vid] = {**identity(row), 'original_text': original, 'candidate_text': candidate}
    if originals.keys() != controls.keys():
        raise ValueError('Cada documento de entrada deve possuir uma C00 intacta')
    ids = [vid for vid, r in variants.items() if r['category'] in categories]
    rng = random.Random(seed)
    if seed is not None:
        rng.shuffle(ids)
    ids = ids[:limit]
    if not ids:
        raise ValueError('Nenhuma variante selecionada')
    if include_c00:
        paired = [controls[variants[v]['document_id']] for v in ids if variants[v]['category'] in POSITIVE]
        ids = list(dict.fromkeys(ids + paired))
        if seed is not None:
            rng.shuffle(ids)
    return [variants[v] for v in ids]


def evaluate(client, prompt, branch, model, run_id, row):
    # Nenhum identificador, controle ou rótulo entra nas mensagens.
    request = format_branch_request(row['original_text'], branch)
    record = dict(**identity(row), run_id=run_id, model=model, evaluation_call_id=str(uuid4()),
                  execution_status='failed', quality_verdict='not_evaluated', evaluation=None,
                  error_type=None, termination_reason=None, request_id=None, finish_reason=None)
    usage = TokenUsage(llm_calls=1)
    start = time.perf_counter()
    try:
        response, evaluation = invoke_evaluator(client, prompt, request, row['candidate_text'])
        usage = _token_usage(response)
        record.update(request_id=response.request_id, finish_reason=response.finish_reason)
        if evaluation.verdict not in (QualityVerdict.APPROVED, QualityVerdict.REJECTED):
            raise InvalidResponseError('Veredito não decisório')
        record.update(execution_status='completed', quality_verdict=evaluation.verdict.value,
                      evaluation=evaluation.model_dump(mode='json'))
    except Exception as exc:
        # Não persistir o corpo HTTP ou mensagens que possam expor credenciais/textos.
        record['error_type'] = type(exc).__name__
        record['termination_reason'] = 'invalid_response' if isinstance(exc, InvalidResponseError) else 'technical_error'
    record['latency_seconds'] = time.perf_counter() - start
    record['usage'] = usage.model_dump(mode='json', exclude={'schema_version'})
    return record


def save_json(path, payload):
    temporary = path.with_suffix('.tmp')
    temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temporary.replace(path)


def save_summary(directory, manifest, records):
    counts = Counter(r['quality_verdict'] for r in records.values())
    planned = len(manifest['selection'])
    valid = counts['approved'] + counts['rejected']
    save_json(directory / 'summary.json', dict(
        run_id=manifest['run_id'], model=manifest['effective_config']['evaluator']['name'],
        planned=planned, recorded=len(records), pending=planned-len(records),
        approved=counts['approved'], rejected=counts['rejected'], failed=counts['not_evaluated'],
        technical_coverage=valid/planned, llm_calls=sum(r['usage']['llm_calls'] for r in records.values()),
        errors=Counter(r['error_type'] for r in records.values() if r['error_type']),
    ))


def metadata(record):
    return {**{k: v for k, v in record.items() if k not in ('usage', 'evaluation')}, **record['usage']}


def check_resume(directory, manifest):
    prior = json.loads((directory / 'manifest.json').read_text(encoding='utf-8'))
    for key in ('experiment', 'manifest_version', 'run_id', 'effective_config', 'selection', 'input_sha256', 'prompt_hashes'):
        if prior[key] != manifest[key]:
            raise ValueError(f'Retomada recusada: {key} divergente')
    return prior


def execute(directory, manifest, rows, runtime, prompt, workers, resume):
    # O JSONL é a fonte de verdade. Uma retomada reconstitui o CSV e o resumo.
    with (directory / '.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        path = directory / 'manifest.json'
        if resume:
            manifest = check_resume(directory, manifest)
        else:
            save_json(path, manifest)
            (directory / 'results.jsonl').touch(exist_ok=False)
        records = load_results(directory, manifest, repair=True)
        pending = iter(r for r in rows if r['variant_id'] not in records)
        model = runtime.model(ModelRole.EVALUATOR).name
        client = ModelClientFactory().create(runtime, ModelRole.EVALUATOR) if len(records) < len(rows) else None
        stopped = False

        def stop(signum, frame):
            nonlocal stopped
            stopped = True  # Não submeter novas variantes; persistir as chamadas em curso.

        signal.signal(signal.SIGINT, stop)
        signal.signal(signal.SIGTERM, stop)
        save_summary(directory, manifest, records)
        with (directory / 'results.jsonl').open('a', encoding='utf-8') as log, \
                (directory / 'metadata_per_text.csv').open('w', encoding='utf-8', newline='') as meta, \
                ThreadPoolExecutor(workers) as pool, tqdm(total=len(rows), initial=len(records)) as progress:
            fields = [*IDENTITY, 'run_id', 'model', 'evaluation_call_id', 'execution_status', 'quality_verdict',
                      'error_type', 'termination_reason', 'request_id', 'finish_reason', 'latency_seconds',
                      'input_tokens', 'output_tokens', 'total_tokens', 'llm_calls']
            writer = csv.DictWriter(meta, fieldnames=fields)
            writer.writeheader()
            writer.writerows(metadata(r) for r in records.values())
            meta.flush()
            futures = set()
            while True:
                while not stopped and len(futures) < workers:
                    row = next(pending, None)
                    if row is None:
                        break
                    futures.add(pool.submit(evaluate, client, prompt, runtime.branches[0], model,
                                            manifest['run_id'], row))
                if not futures:
                    break
                done, futures = wait(futures, return_when=FIRST_COMPLETED)
                for future in done:
                    record = future.result()
                    print(json.dumps(record, ensure_ascii=False), file=log, flush=True)
                    os.fsync(log.fileno())
                    records[record['variant_id']] = record
                    writer.writerow(metadata(record))
                    meta.flush()
                    save_summary(directory, manifest, records)
                    progress.update()
                    if record['error_type'] in ('AuthenticationError', 'ConfigurationError'):
                        stopped = True
        if stopped:
            raise SystemExit('Execução interrompida. Confira summary.json antes de retomar.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, required=True)
    parser.add_argument('--categories', nargs='+', choices=sorted(CATEGORIES))
    parser.add_argument('--limit', type=int)
    parser.add_argument('--include-c00', action='store_true', help='Adicionar C00 dos P selecionados após o limite')
    parser.add_argument('--workers', type=int)
    parser.add_argument('--seed', type=int)
    parser.add_argument('--run-id', type=UUID)
    parser.add_argument('--resume', action='store_true')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--dry-run', action='store_true', help='Validar sem criar arquivos ou clientes (padrão)')
    mode.add_argument('--execute', action='store_true', help='Autorizar chamadas ao provedor')
    args = parser.parse_args()
    if args.resume and not args.run_id:
        parser.error('--resume exige --run-id')
    source = resolve_project_path(args.config)
    cfg = Settings.model_validate(yaml.safe_load(source.read_text(encoding='utf-8')))
    workers = args.workers if args.workers is not None else cfg.execution.workers
    seed = args.seed if args.seed is not None else cfg.execution.shuffle_seed
    if workers < 1 or (args.limit is not None and args.limit < 1):
        parser.error('--workers e --limit devem ser positivos')
    # Congela o A2 fornecido, inclusive quando o ambiente contém overrides LSG_*.
    a2, ref = load_effective_config(cfg.a2_config, environ={})
    runtime = a2.to_run_config()
    branch, = runtime.branches
    prompt_path = runtime.prompts.for_role(ModelRole.EVALUATOR)
    if (runtime.active_roles != (ModelRole.SIMPLIFIER, ModelRole.EVALUATOR)
            or (branch.branch_id, branch.target_audience, branch.intensity) != ('aggressive', 'Público geral', 'strong')
            or prompt_path != resolve_project_path('prompts/avaliador.txt')):
        parser.error('Configuração incompatível com A2 aggressive')
    prompt = prompt_path.read_text(encoding='utf-8')
    input_path = resolve_project_path(cfg.input)
    categories = sorted(set(args.categories or CATEGORIES))
    rows = select(input_path, categories, seed, args.limit, args.include_c00)
    run_id = str(args.run_id or uuid4())
    directory = resolve_project_path(cfg.execution.directory) / run_id
    if directory.parent.parent != OUTPUT.resolve():
        parser.error('Use output/rei/evaluator_robustness/<modelo> como diretório')
    settings = runtime.model(ModelRole.EVALUATOR)
    effective = dict(evaluator=settings.model_dump(mode='json'), branch=branch.model_dump(mode='json'),
                     input=str(input_path), a2_config=str(ref), prompt=str(prompt_path), workers=workers,
                     shuffle_seed=seed, limit=args.limit, categories=categories, include_c00=args.include_c00)
    manifest = dict(experiment=EXPERIMENT, manifest_version='1.0', run_id=run_id,
                    created_at=datetime.now(timezone.utc).isoformat(), config_source=str(source),
                    effective_config=effective, selection=[identity(r) for r in rows],
                    input_sha256=sha256_file(input_path), prompt_hashes={'evaluator': sha256_file(prompt_path)},
                    a2_sha256=sha256_file(ref))
    print(settings.name, len(rows), 'variantes:', dict(sorted(Counter(r['category'] for r in rows).items())))
    if not args.execute:
        if args.resume:
            prior = check_resume(directory, manifest)
            print('Registros já gravados:', len(load_results(directory, prior)))
        print('Dry-run: nenhuma chamada ou escrita.')
        return
    if not args.resume:
        manifest.update(git=_git_metadata(), dependencies=_dependency_versions())
        directory.mkdir(parents=True, exist_ok=False)
    print('Run:', directory, flush=True)
    execute(directory, manifest, rows, runtime, prompt, workers, args.resume)


if __name__ == '__main__':
    main()
