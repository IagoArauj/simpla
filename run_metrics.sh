#!/usr/bin/env bash
set -eu

usage() {
    cat <<'EOF'
Uso: bash run_metrics.sh --input PASTA_DA_RUN [PASTA_DA_RUN ...] [--podman]

Execute na raiz do projeto. Cada pasta deve conter results.jsonl e manifest.json.
Roda NILC-Metrix para cada run e, depois, BERTScore/ROUGE-L/SARI e
metrics.analyze conjuntamente para todas as runs.

  --input PASTA...  Uma ou mais pastas de execução a analisar
  --podman          Usa a rede Podman nilcmetrix (ou NILC_METRIX_PODMAN_NETWORK)
  --help            Mostra esta ajuda
EOF
}

inputs=()
use_podman=false

while [[ $# -gt 0 ]]; do
    case "$1" in
        --help)
            usage
            exit 0
            ;;
        --input)
            shift
            before=${#inputs[@]}
            while [[ $# -gt 0 && "$1" != --* ]]; do
                if [[ -z "$1" ]]; then
                    usage >&2
                    exit 2
                fi
                inputs+=("$1")
                shift
            done
            if [[ ${#inputs[@]} -eq $before ]]; then
                usage >&2
                exit 2
            fi
            ;;
        --podman)
            if [[ "$use_podman" == true ]]; then
                usage >&2
                exit 2
            fi
            use_podman=true
            shift
            ;;
        *)
            usage >&2
            exit 2
            ;;
    esac
done

if [[ ${#inputs[@]} -eq 0 ]]; then
    usage >&2
    exit 2
fi

nilc_options=()
if [[ "$use_podman" == true ]]; then
    script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
    nilc_options=(--script "$script_dir/metrics/run_nilcmetrix_podman.sh" --fail-fast)
fi

runner=(uv run --python 3.12 --extra metrics --extra analysis python)
for input in "${inputs[@]}"; do
    "${runner[@]}" compute_metrics.py --nilc-metrix-folder ../nilcmetrix \
        --input "$input/results.jsonl" --resume --workers 4 "${nilc_options[@]}"
done
"${runner[@]}" -m metrics.semantic --run-dir "${inputs[@]}"
#"${runner[@]}" -m metrics.analyze --run-dir "${inputs[@]}"
