import os

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator
from pydantic import BaseModel

from features import encode, ID_COL

MODEL_PATH = os.getenv("MODEL_PATH", "/models/model.joblib")

app = FastAPI(title="Model Service Burnout")
Instrumentator().instrument(app).expose(app)
state = {}


class PredictRequest(BaseModel):
    records: list[dict]


@app.on_event("startup")
def load():
    if not os.path.exists(MODEL_PATH):
        return  # readiness mengembalikan 503
    ck = joblib.load(MODEL_PATH)
    state.update(model=ck["model"], labels=ck["labels"])


@app.get("/healthz")
def liveness():
    return {"status": "alive"}


@app.get("/readyz")
def readiness():
    if "model" not in state:
        raise HTTPException(503, "model belum siap")
    return {"status": "ready"}


@app.post("/predict")
def predict(req: PredictRequest):
    if "model" not in state:
        raise HTTPException(503, "model belum siap")
    if not req.records:
        raise HTTPException(400, "records kosong")

    try:
        df = pd.DataFrame(req.records)
        X = encode(df)
    except ValueError as e:
        raise HTTPException(400, str(e))

    proba = state["model"].predict_proba(X)
    labels = state["labels"]
    ids = df[ID_COL].tolist() if ID_COL in df.columns else list(range(len(df)))

    return [
        {"student_id": ids[i],
         "prediksi": labels[int(proba[i].argmax())],
         "probabilitas": {l: round(float(p), 4) for l, p in zip(labels, proba[i])}}
        for i in range(len(df))
    ]
