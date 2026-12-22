"""Contratos locais da REI para execução e análise, sem clientes de LLM."""
from __future__ import annotations

import json
from hashlib import sha256
from pathlib import Path

EXPERIMENT = 'evaluator_robustness'
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'output/rei' / EXPERIMENT
POSITIVE = {f'P{i:02}' for i in range(1, 9)}
NEGATIVE = {'C00', 'C02'}
CATEGORIES = POSITIVE | NEGATIVE | {'C01', 'C03'}
SEMANTIC = {'omission', 'distortion', 'hallucination', 'technical_term_loss'}
IDENTITY = ('document_id', 'variant_id', 'category', 'original_sha256', 'candidate_sha256')


def digest(text):
    return sha256(text.encode('utf-8')).hexdigest()


def identity(row):
    return {key: row[key] for key in IDENTITY}


def load_results(directory, manifest, *, repair=False):
    """Leitura estrita; só a retomada pode remover uma última linha incompleta."""
    selected = {row['variant_id']: row for row in manifest['selection']}
    if len(selected) != len(manifest['selection']) or not selected:
        raise ValueError('Seleção vazia ou duplicada')
    model = manifest['effective_config']['evaluator']['name']
    records = {}
    path = directory / 'results.jsonl'
    with path.open('rb+' if repair else 'rb') as stream:
        while True:
            start = stream.tell()
            line = stream.readline()
            if not line:
                break
            try:
                row = json.loads(line)
            except (json.JSONDecodeError, UnicodeDecodeError):
                if not repair or line.endswith(b'\n'):
                    raise
                stream.truncate(start)
                break
            vid = row['variant_id']
            if (vid in records or selected.get(vid) != identity(row) or row['model'] != model
                    or row['run_id'] != manifest['run_id']):
                raise ValueError(f'Registro duplicado ou incompatível em {path}: {vid}')
            verdict = row['quality_verdict']
            if row['execution_status'] == 'completed':
                result = row['evaluation']
                if (verdict not in ('approved', 'rejected') or result['verdict'] != verdict
                        or bool(result['issues']) != (verdict == 'rejected')):
                    raise ValueError(f'Veredito inconsistente: {vid}')
            elif row['execution_status'] != 'failed' or verdict != 'not_evaluated' or row['evaluation'] is not None:
                raise ValueError(f'Falha técnica inconsistente: {vid}')
            records[vid] = row
            if repair and not line.endswith(b'\n'):
                stream.write(b'\n')
                break
    return records
