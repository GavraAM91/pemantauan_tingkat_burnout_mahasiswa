import os

import pandas as pd
import requests
import streamlit as st

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("Pemantau Tingkat Burnout Mahasiswa")
st.caption("Model ini memprediksi tingkat burnout dari data survei. Hasilnya indikasi statistik, bukan diagnosis.")

f = st.file_uploader("Unggah CSV data mahasiswa", type="csv")

if f and st.button("Analisis"):
    with st.spinner("Menganalisis data..."):
        r = requests.post(f"{BACKEND_URL}/analisis",
                          files={"file": (f.name, f.getvalue(), "text/csv")}, timeout=60)
    if r.status_code == 200:
        data = r.json()
        st.metric("Jumlah mahasiswa", data["jumlah"])
        st.bar_chart(pd.Series(data["ringkasan"]))
        st.dataframe(pd.DataFrame(data["hasil"]).head(200))
    else:
        st.error(r.json().get("detail", "Gagal memproses"))
