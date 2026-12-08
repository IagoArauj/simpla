#!/usr/bin/env bash
set -eu

usage() {
    cat <<'EOF'
Uso: bash run_metrics.sh --input PASTA_DA_RUN

Execute na raiz do projeto. A pasta da run deve conter results.jsonl e manifest.json.
Roda NILC-Metrix (em ../nilcmetrix), BERTScore/ROUGE-L/SARI e metrics.analyze, nessa ordem.

  --input PASTA_DA_RUN  Pasta da execução a analisar
  --help               Mostra esta ajuda
EOF
}

case "${1:-}" in
    --help)
        usage
        exit 0
        ;;
    --input)
        if [[ $# -ne 2 || -z "$2" ]]; then
            usage >&2
            exit 2
        fi
        input="$2"
        ;;
    *)
        usage >&2
        exit 2
        ;;
esac

runner=(uv run --python 3.12 --extra metrics --extra analysis python)
"${runner[@]}" compute_metrics.py --nilc-metrix-folder ../nilcmetrix --input "$input/results.jsonl" --resume --workers 4
"${runner[@]}" -m metrics.semantic --run-dir "$input"
"${runner[@]}" -m metrics.analyze --run-dir "$input"
