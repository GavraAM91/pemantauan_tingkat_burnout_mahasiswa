"""Latih gradient boosting untuk memprediksi tingkat burnout, lalu catat ke MLflow."""
import hashlib
import os
import sys

import joblib
import mlflow
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import accuracy_score, f1_score

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "service"))
from features import TARGET, LABELS, encode  # noqa: E402
from prepare import DATA, load, split  # noqa: E402

ARTIFACT_PATH = os.getenv("ARTIFACT_PATH", "artifacts/model.joblib")
PARAMS = dict(max_iter=200, learning_rate=0.05, max_leaf_nodes=31, random_state=0)


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


if __name__ == "__main__":
    mlflow.set_tracking_uri(os.getenv("MLFLOW_URI", "http://localhost:5000"))
    mlflow.set_experiment("burnout-mahasiswa")

    df = load()
    train, test = split(df)
    X_tr, y_tr = encode(train), train[TARGET]
    X_te, y_te = encode(test), test[TARGET]

    clf = HistGradientBoostingClassifier(**PARAMS)
    clf.fit(X_tr, y_tr)

    pred = clf.predict(X_te)
    acc = accuracy_score(y_te, pred)
    f1 = f1_score(y_te, pred, average="macro", labels=LABELS)

    with mlflow.start_run(run_name="hgb_v1"):
        mlflow.log_params({
            **PARAMS,
            "n_train": len(train),
            "n_test": len(test),
            "data_path": DATA,
            "data_sha256": sha256_file(DATA),
        })
        mlflow.log_metrics({"test_accuracy": acc, "test_macro_f1": f1})

        os.makedirs(os.path.dirname(ARTIFACT_PATH) or ".", exist_ok=True)
        joblib.dump({"model": clf, "labels": LABELS}, ARTIFACT_PATH)
        mlflow.log_artifact(ARTIFACT_PATH)

    print(f"tersimpan {ARTIFACT_PATH} | acc={acc:.4f} macro_f1={f1:.4f}")
