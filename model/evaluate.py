"""Evaluasi model terhadap data uji dan bandingkan dengan baseline."""
import os
import sys

import joblib
import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "service"))
from features import TARGET, LABELS, encode  # noqa: E402
from prepare import load, split  # noqa: E402

ARTIFACT_PATH = os.getenv("ARTIFACT_PATH", "artifacts/model.joblib")
OUT = os.getenv("RESULT_PATH", "../experiments/results/evaluasi.txt")

if __name__ == "__main__":
    ck = joblib.load(ARTIFACT_PATH)
    clf = ck["model"]

    _, test = split(load())
    X, y = encode(test), test[TARGET]
    pred = clf.predict(X)

    majority = test[TARGET].value_counts().idxmax()
    base_pred = np.array([majority] * len(y))
    rng = np.random.default_rng(0)
    rand_pred = rng.choice(LABELS, size=len(y))

    lines = [
        f"Model GB acc={accuracy_score(y, pred):.4f} macro_f1={f1_score(y, pred, average='macro', labels=LABELS):.4f}",
        f"Baseline mayoritas ({majority}) acc={accuracy_score(y, base_pred):.4f}",
        f"Baseline acak acc={accuracy_score(y, rand_pred):.4f}",
        "", "Classification report:",
        classification_report(y, pred, labels=LABELS, zero_division=0),
        "Confusion matrix (baris=aktual, kolom=prediksi, urutan Low/Medium/High):",
        str(confusion_matrix(y, pred, labels=LABELS)),
    ]
    text = "\n".join(lines)
    print(text)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text + "\n")
