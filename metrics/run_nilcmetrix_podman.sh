#!/usr/bin/env bash
set -eu

# compute_metrics.py executa este script no diretório do NILC-Metrix.
exec podman run --rm --pull=never \
    --network "${NILC_METRIX_PODMAN_NETWORK:-nilcmetrix}" \
    --volume "$PWD:/opt/text_metrics:ro,z" \
    --workdir /opt/text_metrics \
    localhost/cohmetrix:noble python3 run_min.py "$1"
