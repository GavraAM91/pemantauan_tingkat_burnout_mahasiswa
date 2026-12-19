#!/usr/bin/env bash
# Pemakaian: ./experiments/run_scenario.sh <K|A|B|C> <nomor_run>
set -euo pipefail
cd "$(dirname "$0")/.."

SKENARIO="${1:?isi K, A, B, atau C}"
RUN="${2:?isi nomor run, misalnya 1}"
DURASI=150

case "$SKENARIO" in
  K) export MODEL_CPUS=2    MODEL_MEM=1g ;;
  A) export MODEL_CPUS=1    MODEL_MEM=512m ;;
  B) export MODEL_CPUS=0.5  MODEL_MEM=256m ;;
  C) export MODEL_CPUS=0.25 MODEL_MEM=128m ;;
  *) echo "skenario harus K, A, B, atau C"; exit 1 ;;
esac

LABEL="${SKENARIO}-run${RUN}"
OUT="experiments/results/usage-${LABEL}.csv"
mkdir -p experiments/results

curl -sf localhost:8000/readyz > /dev/null || { echo "backend belum siap"; exit 1; }

docker compose -f docker/docker-compose.yml up -d --force-recreate model-service
sleep 20

./experiments/collect_cgroup_local.sh "before-${LABEL}" > /dev/null

# Catat CPU dan memori model-service setiap 2 detik di latar belakang
echo "waktu,cpu_persen,mem_usage" > "$OUT"
(
  END=$((SECONDS + DURASI))
  while [ $SECONDS -lt $END ]; do
    docker stats --no-stream --format '{{.Name}},{{.CPUPerc}},{{.MemUsage}}' \
      | grep model-service \
      | while IFS=, read -r n c m; do echo "$(date +%T),$c,$m" >> "$OUT"; done
    sleep 2
  done
) &
SPID=$!

k6 run --summary-export "experiments/results/k6-${LABEL}.json" experiments/loadtest.js || true

wait $SPID
./experiments/collect_cgroup_local.sh "after-${LABEL}" > /dev/null
echo "selesai ${LABEL}"
