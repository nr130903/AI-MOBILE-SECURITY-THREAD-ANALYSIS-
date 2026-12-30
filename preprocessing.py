"""Shared input validation and feature preparation for SmartShield."""
import pandas as pd

FEATURES = [
    "failed_logins",
    "network_activity",
    "app_install_count",
    "permission_changes",
    "background_activity",
]
OPTIONAL_LABEL = "risk_label"

def prepare_features(data: pd.DataFrame) -> pd.DataFrame:
    missing = [column for column in FEATURES if column not in data.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))

    cleaned = data.copy()
    for column in FEATURES:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    cleaned = cleaned.dropna(subset=FEATURES)
    if cleaned.empty:
        raise ValueError("No usable rows found. Check that feature columns contain numbers.")

    return cleaned

def load_csv(uploaded_file) -> pd.DataFrame:
    try:
        data = pd.read_csv(uploaded_file)
    except Exception as exc:
        raise ValueError(f"Could not read the CSV file: {exc}") from exc
    if data.empty:
        raise ValueError("The uploaded CSV is empty.")
    return data
