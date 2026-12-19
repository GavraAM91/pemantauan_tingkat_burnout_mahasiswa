# Dataset

File: `student_mental_health_burnout.csv` (150.000 baris, 20 kolom), diunggah dari `archive.zip`.

- 18 fitur: 12 numerik, 4 ordinal (stress_level, sleep_quality, internet_quality, year), 2 nominal (gender, course) yang di-one-hot.
- Kolom `student_id` hanya sebagai pengenal di keluaran prediksi.
- Label: `burnout_level` (Low, Medium, High), seimbang sekitar 33% per kelas.
- Korelasi antar fitur numerik mendekati nol. Pola ini biasanya muncul pada data yang dibangkitkan secara acak.
- Integritas berkas dicatat dengan SHA-256 di setiap run MLflow (parameter `data_sha256`).

## Sumber dan lisensi

TODO: isi URL sumber resmi, nama pengumpul, dan lisensi dataset sebelum dikumpulkan. Sumber dan lisensi belum diketahui dari berkas yang diunggah.
