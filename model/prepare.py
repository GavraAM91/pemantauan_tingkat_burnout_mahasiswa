"""Muat dataset, validasi kolom, dan buat pembagian train/test bertingkat."""
import os

import pandas as pd
from sklearn.model_selection import train_test_split

from service.features import REQUIRED_COLUMNS, TARGET, LABELS

DATA = os.getenv("DATA_PATH", "data/student_mental_health_burnout.csv")


def load(path: str = DATA) -> pd.DataFrame:
    df = pd.read_csv(path)
    missing = [c for c in REQUIRED_COLUMNS + [TARGET] if c not in df.columns]
    if missing:
        raise ValueError(f"kolom hilang di dataset: {missing}")
    bad = set(df[TARGET].unique()) - set(LABELS)
    if bad:
        raise ValueError(f"label tidak dikenal: {bad}")
    return df.dropna(subset=REQUIRED_COLUMNS + [TARGET]).reset_index(drop=True)


def split(df: pd.DataFrame, seed: int = 42):
    train, test = train_test_split(
        df, test_size=0.2, stratify=df[TARGET], random_state=seed)
    return train.reset_index(drop=True), test.reset_index(drop=True)
