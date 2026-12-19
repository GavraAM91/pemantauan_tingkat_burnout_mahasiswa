# Dokumentasi Model

- **Nama:** HistGradientBoostingClassifier
- **Sumber:** pustaka scikit-learn, https://scikit-learn.org
- **Versi:** scikit-learn 1.4.2
- **Lisensi:** BSD-3-Clause
- **Jenis:** model machine learning, dilatih sendiri pada dataset student_mental_health_burnout.csv. Tidak memakai model pretrained atau API pihak ketiga.
- **Alasan pemilihan:** cepat dilatih dan dijalankan di CPU, cocok untuk data tabular, tidak membutuhkan GPU. Autoencoder dan model deret waktu tidak sesuai karena data berupa satu baris per mahasiswa.
- **Dijalankan sebagai:** service sendiri (model-service, port 8001), dikontainerisasi dan diorkestrasi di Kubernetes.

## Data uji

- 80% latih dan 20% uji (30.000 baris), dibagi bertingkat per kelas, random_state 42.

## Hasil pada data uji

Sumber: `experiments/results/evaluasi.txt`.

- Akurasi model: sekitar 0,333
- Macro F1: sekitar 0,31
- Baseline mayoritas: sekitar 0,335
- Baseline acak: sekitar 0,333

Model setara tebakan acak. Hasil ini dilaporkan apa adanya. Tidak ada kesimpulan tentang hubungan faktor gaya hidup dengan burnout dari hasil ini.
