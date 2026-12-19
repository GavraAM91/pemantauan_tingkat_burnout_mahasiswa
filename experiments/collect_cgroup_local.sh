#!/usr/bin/env bash
# Simpan cpu.stat dan memory.events dari model-service.
# Pemakaian: ./experiments/collect_cgroup_local.sh <label>
set -euo pipefail
LABEL="${1:?beri label, misalnya before-A-run1}"
C=$(docker ps --format '{{.Names}}' | grep model-service | head -1)
OUT="$(dirname "$0")/results/cgroup-${LABEL}.txt"
mkdir -p "$(dirname "$OUT")"
{
  echo "== $(date -Iseconds) $C"
  echo "-- cpu.stat"
  docker exec "$C" cat /sys/fs/cgroup/cpu.stat
  echo "-- memory.events"
  docker exec "$C" cat /sys/fs/cgroup/memory.events
} | tee "$OUT"
