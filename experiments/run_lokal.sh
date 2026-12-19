#!/bin/bash
# Menjalankan load test lokal beberapa kali dan menyimpan hasilnya.
cd "$(dirname "$0")/.."

OUT=experiments/results
RUNS=${RUNS:-3}
JEDA=${JEDA:-60}
LOG=$OUT/lokal-ringkasan.txt
mkdir -p "$OUT"

echo "Ringkasan load test lokal" > "$LOG"

for i in $(seq 1 "$RUNS"); do
  MULAI=$(date '+%Y-%m-%d %H:%M:%S')
  echo "Run $i mulai  : $MULAI" | tee -a "$LOG"

  # k6 keluar dengan kode error saat threshold terlewati, jadi jangan hentikan script
  k6 run --no-color --summary-trend-stats "avg,min,med,p(95),p(99),max" \
    experiments/loadtest.js > "$OUT/lokal-run$i.txt" 2>&1 || true

  SELESAI=$(date '+%Y-%m-%d %H:%M:%S')
  echo "Run $i selesai: $SELESAI" | tee -a "$LOG"
  grep -E "http_req_duration|http_req_failed|http_reqs" "$OUT/lokal-run$i.txt" >> "$LOG"
  echo "" >> "$LOG"

  if [ "$i" -lt "$RUNS" ]; then
    echo "Jeda $JEDA detik sebelum run berikutnya..."
    sleep "$JEDA"
  fi
done

echo "Selesai. Hasil ada di $LOG"
