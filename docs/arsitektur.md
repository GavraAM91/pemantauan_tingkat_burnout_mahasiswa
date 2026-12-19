# Arsitektur Sistem

```
Pengguna
   │
   ▼
Frontend (Streamlit, 8501)
   │  POST /analisis (CSV)
   ▼
Backend (FastAPI, 8000)  ── validasi kolom, batas 5.000 baris
   │  POST /predict (records)
   ▼
Model Service (FastAPI + scikit-learn, 8001)  ── memuat model.joblib
   │
   ▼
prediksi + probabilitas ── kembali ke backend ── ringkasan ── frontend

Prometheus (9090) ── scrape /metrics dari backend dan model-service
```

- **Frontend:** halaman unggah, grafik ringkasan, dan tabel hasil.
- **Backend:** memeriksa format CSV, kolom wajib, dan jumlah baris, lalu meneruskan ke model service.
- **Model service:** mengubah data menjadi fitur numerik dan menjalankan model.
- **Prometheus:** mengumpulkan latency, jumlah request, dan tingkat error dari backend dan model service.
