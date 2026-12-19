# Pemantau Tingkat Burnout Mahasiswa

Proyek UAS Sistem Operasi, Prodi S1 Kecerdasan Artifisial, Universitas Negeri Surabaya.

Sistem menerima CSV data survei mahasiswa, memprediksi tingkat burnout (Low, Medium, High) dengan model machine learning yang dijalankan sebagai service sendiri, lalu menampilkan ringkasannya. Hasil adalah indikasi statistik, bukan diagnosis. Akurasi model setara tebakan acak (lihat `experiments/results/evaluasi.txt`).

## Tim

| No | Nama | NIM | Peran |
|---|---|---|---|
| 1 | Gavra Avra Maheswara | 25032014072 | Docker dan Kubernetes |
| 2 | Maria Bryghita Sora Gracya | 25032014044 | Artificial Intelligence |
| 3 | Alexander Theodore Valerian H. S | 25032014041 | MLOps |
| 4 | Bibika Firmansyah | 25032014083 | Resource Management |

## Struktur

| Folder | Isi |
|---|---|
| `app/` | Backend (FastAPI) dan frontend (Streamlit) |
| `model/` | Training, evaluasi, dan model service |
| `docker/` | Dockerfile tiap service, docker-compose, konfigurasi Prometheus |
| `k8s/` | Manifest Kubernetes (Deployment, Service, ConfigMap, probe, HPA) |
| `mlops/` | Makefile untuk train, build, deploy |
| `experiments/` | Load test, skrip skenario, hasil eksperimen |
| `docs/` | Dokumentasi model, dataset, arsitektur, dan deployment |

## Menjalankan lokal

Butuh Python 3.11 dan Docker.

1. Pasang dependensi training: `pip install -r model/requirements.txt`
2. Latih model: `make -C mlops train`
3. Build image: `make -C mlops build`
4. Buat file password Grafana: `cp docker/.env.example docker/.env`, lalu isi `GRAFANA_PASSWORD`.
5. Jalankan semua service: `docker compose -f docker/docker-compose.yml up -d`
6. Buka http://localhost:8501, unggah `experiments/sample/sample_200.csv`, lalu klik **Analisis**.

Prometheus ada di http://localhost:9090 dan mengambil metrik dari `/metrics` backend dan model service. Grafana ada di http://localhost:3000 (login `admin`, password dari `docker/.env`). Di Grafana, data source Prometheus sudah terpasang otomatis; buat dashboard dengan query latency p95, request per detik, dan tingkat error.

## Eksperimen sumber daya

Lihat `experiments/README.md`.

## Kubernetes

Lihat `docs/deployment.md` untuk cluster lokal dengan kind dan untuk GKE.
