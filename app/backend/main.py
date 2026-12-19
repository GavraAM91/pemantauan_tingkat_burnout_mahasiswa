import io
import os

import httpx
import pandas as pd
from fastapi import FastAPI, HTTPException, UploadFile
from prometheus_fastapi_instrumentator import Instrumentator

MODEL_URL = os.getenv("MODEL_URL", "http://model-service:8001")
MAX_ROWS = int(os.getenv("MAX_ROWS", "5000"))

REQUIRED = [
    "student_id", "age", "gender", "course", "year", "daily_study_hours",
    "daily_sleep_hours", "screen_time_hours", "stress_level", "anxiety_score",
    "depression_score", "academic_pressure_score", "financial_stress_score",
    "social_support_score", "physical_activity_hours", "sleep_quality",
    "attendance_percentage", "cgpa", "internet_quality",
]

app = FastAPI(title="Backend Burnout")
Instrumentator().instrument(app).expose(app)


@app.get("/healthz")
def liveness():
    return {"status": "alive"}


@app.get("/readyz")
async def readiness():
    async with httpx.AsyncClient(timeout=2) as c:
        r = await c.get(f"{MODEL_URL}/readyz")
    if r.status_code != 200:
        raise HTTPException(503, "model service belum siap")
    return {"status": "ready"}


@app.post("/analisis")
async def analisis(file: UploadFile):
    raw = await file.read()

    try:
        df = pd.read_csv(io.BytesIO(raw))
    except Exception as e:
        raise HTTPException(400, f"CSV tidak bisa dibaca: {e}")

    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise HTTPException(400, f"kolom hilang: {missing}")
    if len(df) == 0:
        raise HTTPException(400, "CSV kosong")
    if len(df) > MAX_ROWS:
        raise HTTPException(413, f"maksimal {MAX_ROWS} baris per permintaan")

    records = df[REQUIRED].where(df[REQUIRED].notna(), None).to_dict(orient="records")

    async with httpx.AsyncClient(timeout=30) as c:
        r = await c.post(f"{MODEL_URL}/predict", json={"records": records})
    if r.status_code != 200:
        raise HTTPException(502, f"model service gagal: {r.text}")

    hasil = r.json()
    ringkasan = pd.Series([h["prediksi"] for h in hasil]).value_counts().to_dict()
    return {"jumlah": len(hasil), "ringkasan": ringkasan, "hasil": hasil}
