"""Definisi fitur bersama. Dipakai oleh training, model service, dan backend
sehingga urutan dan encoding kolom selalu sama."""
import pandas as pd

TARGET = "burnout_level"
ID_COL = "student_id"
LABELS = ["Low", "Medium", "High"]

NUMERIC = [
    "age", "daily_study_hours", "daily_sleep_hours", "screen_time_hours",
    "anxiety_score", "depression_score", "academic_pressure_score",
    "financial_stress_score", "social_support_score", "physical_activity_hours",
    "attendance_percentage", "cgpa",
]

# Kategori dengan urutan tetap. Nilai di luar daftar dipetakan ke -1.
ORDINAL = {
    "stress_level": ["Low", "Medium", "High"],
    "sleep_quality": ["Poor", "Average", "Good"],
    "internet_quality": ["Poor", "Average", "Good"],
    "year": ["1st", "2nd", "3rd", "4th"],
}

NOMINAL = {
    "gender": ["Male", "Female", "Other"],
    "course": ["BBA", "BCA", "BSc", "BTech", "MBA", "MCA"],
}

FEATURES = NUMERIC + list(ORDINAL) + list(NOMINAL)
REQUIRED_COLUMNS = FEATURES + [ID_COL]

ENCODED_COLUMNS = (
    NUMERIC
    + list(ORDINAL)
    + [f"{c}__{v}" for c, cats in NOMINAL.items() for v in cats]
)


def encode(df: pd.DataFrame) -> pd.DataFrame:
    """Ubah DataFrame mentah menjadi matriks fitur numerik dengan kolom tetap."""
    missing = [c for c in FEATURES if c not in df.columns]
    if missing:
        raise ValueError(f"kolom hilang: {missing}")

    out = pd.DataFrame(index=df.index)
    for c in NUMERIC:
        out[c] = pd.to_numeric(df[c], errors="coerce")
    for c, order in ORDINAL.items():
        mapping = {v: i for i, v in enumerate(order)}
        out[c] = df[c].map(mapping).fillna(-1).astype(float)
    for c, cats in NOMINAL.items():
        for v in cats:
            out[f"{c}__{v}"] = (df[c] == v).astype(float)
    return out[ENCODED_COLUMNS]
