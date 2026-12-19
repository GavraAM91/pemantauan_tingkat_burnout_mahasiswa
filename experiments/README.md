# Eksperimen Sumber Daya

## Tujuan

Mengukur latency, error, CPU, dan memori model service pada tiga konfigurasi sumber daya, serta mencatat kejadian throttling dan OOM dari cgroup.

## Skenario

| Skenario | CPU limit | Memori limit | Keterangan |
|---|---|---|---|
| K | 2 core | 1 GiB | Profiling, untuk menentukan requests dan limits |
| A | 1 core | 512 MiB | Pembanding |
| B | 0,5 core | 256 MiB | Pembanding |
| C | 0,25 core | 128 MiB | Pembanding ketat |

## Cara menjalankan

Pastikan backend sudah berjalan (`docker compose -f docker/docker-compose.yml up -d`).

Satu run:

```bash
./experiments/run_scenario.sh K 1
```

Semua run (profiling, lalu tiga skenario, masing-masing tiga kali):

```bash
./experiments/run_scenario.sh K 1
for s in A B C; do for r in 1 2 3; do ./experiments/run_scenario.sh $s $r; done; done
python experiments/ringkas.py > experiments/results/tabel.md
```

Setiap run sekitar 3 menit. Hasil:
- `k6-<label>.json`: latency p95 dan p99, error rate, throughput
- `usage-<label>.csv`: CPU dan memori dari `docker stats`
- `cgroup-before-<label>.txt` dan `cgroup-after-<label>.txt`: `nr_throttled` dan `oom_kill`

## Requests dan limits

Tentukan dari baris K (limit longgar, tidak terpotong):
- CPU request = CPU median, dibulatkan ke atas
- CPU limit = CPU puncak, dibulatkan ke atas, minimal 1,2 kali request
- Memori request = memori median
- Memori limit = memori puncak ditambah 20%

Jika baris A menunjukkan CPU menempel di 1,00 dan `nr_throttled` naik, catat sebagai temuan.
