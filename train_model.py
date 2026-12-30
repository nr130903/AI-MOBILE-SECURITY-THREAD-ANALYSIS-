"""Train and evaluate the SmartShield Isolation Forest model."""
from pathlib import Path
import json
import joblib
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.metrics import classification_report, confusion_matrix

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "mobile_security_data.csv"
MODEL_DIR = ROOT / "model"
MODEL_PATH = MODEL_DIR / "isolation_forest.joblib"
REPORT_PATH = MODEL_DIR / "evaluation_report.txt"

FEATURES = [
    "failed_logins",
    "network_activity",
    "app_install_count",
    "permission_changes",
    "background_activity",
]

def main():
    data = pd.read_csv(DATA_PATH)
    missing = [c for c in FEATURES + ["risk_label"] if c not in data.columns]
    if missing:
        raise ValueError(f"Dataset is missing columns: {missing}")

    # Train only on rows labelled normal. Labels are used here to create a
    # simple demonstration training workflow, not as model input features.
    normal_rows = data[data["risk_label"].astype(str).str.lower() == "normal"]
    if len(normal_rows) < 30:
        raise ValueError("At least 30 normal training rows are required.")

    X_train = normal_rows[FEATURES].apply(pd.to_numeric, errors="coerce").dropna()

    model = IsolationForest(
        n_estimators=150,
        contamination=0.05,
        random_state=42
    )
    model.fit(X_train)

    # Evaluate on the complete synthetic sample. This is a demonstration
    # evaluation, not a substitute for testing on independent real-world data.
    X_all = data[FEATURES].apply(pd.to_numeric, errors="coerce")
    valid = X_all.notna().all(axis=1)
    X_eval = X_all.loc[valid]
    y_true = data.loc[valid, "risk_label"].astype(str).str.lower().eq("suspicious").astype(int)
    y_pred = (model.predict(X_eval) == -1).astype(int)

    report = classification_report(
        y_true, y_pred,
        target_names=["normal", "suspicious"],
        zero_division=0
    )
    matrix = confusion_matrix(y_true, y_pred).tolist()

    MODEL_DIR.mkdir(exist_ok=True)
    joblib.dump({"model": model, "features": FEATURES}, MODEL_PATH)

    summary = (
        "SMARTSHIELD - DEMONSTRATION EVALUATION\n"
        "======================================\n"
        "Dataset: synthetic demonstration data\n"
        f"Rows evaluated: {len(X_eval)}\n"
        f"Training rows (normal only): {len(X_train)}\n\n"
        "Classification report:\n"
        f"{report}\n"
        f"Confusion matrix [ [TN, FP], [FN, TP] ]: {matrix}\n\n"
        "Caution: these results describe only this synthetic dataset. "
        "They do not establish real-world mobile threat detection performance.\n"
    )
    REPORT_PATH.write_text(summary, encoding="utf-8")
    print(f"Model saved to: {MODEL_PATH}")
    print(f"Evaluation report saved to: {REPORT_PATH}")
    print(summary)

if __name__ == "__main__":
    main()
