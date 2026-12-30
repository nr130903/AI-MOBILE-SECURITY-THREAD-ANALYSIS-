"""SmartShield - minimal mobile activity anomaly analysis dashboard."""
from pathlib import Path
import joblib
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from preprocessing import prepare_features, load_csv

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "model" / "isolation_forest.joblib"

st.set_page_config(page_title="SmartShield", page_icon="🛡️", layout="wide")

st.title("🛡️ SmartShield")
st.caption("AI Mobile Security Threat Analyzer | SIC 2.0-22")
st.write(
    "Upload a CSV containing smartphone activity measurements. "
    "The model highlights records that differ from the patterns learned during training."
)

st.info(
    "Educational prototype: this app analyzes supplied records only. "
    "It does not monitor a phone, confirm malware, or prove that an attack occurred."
)

if not MODEL_PATH.exists():
    st.error("The trained model was not found. In the VS Code terminal, first run: python model/train_model.py")
    st.stop()

bundle = joblib.load(MODEL_PATH)
model = bundle["model"]
features = bundle["features"]

with st.expander("Required CSV columns and meanings", expanded=False):
    st.dataframe(pd.DataFrame({
        "Column": features,
        "Meaning": [
            "Count of failed login attempts in the observation period",
            "Relative network activity measurement (demo units)",
            "Count of recently installed apps",
            "Count of permission changes",
            "Relative background activity measurement (demo units)",
        ]
    }), hide_index=True, use_container_width=True)

uploaded = st.file_uploader("Upload mobile activity CSV", type=["csv"])

if uploaded is not None:
    try:
        raw = load_csv(uploaded)
        prepared = prepare_features(raw)
        st.subheader("Uploaded data")
        st.dataframe(raw.head(20), use_container_width=True)

        if st.button("Analyze activity", type="primary"):
            predictions = model.predict(prepared[features])
            anomaly_scores = model.decision_function(prepared[features])

            results = prepared.copy()
            results["prediction"] = [
                "Unusual pattern" if value == -1 else "No unusual pattern detected"
                for value in predictions
            ]
            results["anomaly_score"] = anomaly_scores.round(4)

            unusual_count = int((predictions == -1).sum())
            normal_count = int((predictions == 1).sum())

            st.subheader("Analysis summary")
            c1, c2, c3 = st.columns(3)
            c1.metric("Records analyzed", len(results))
            c2.metric("No unusual pattern", normal_count)
            c3.metric("Unusual patterns", unusual_count)

            if unusual_count:
                st.warning(
                    f"The model flagged {unusual_count} record(s) for review. "
                    "These are anomalies, not confirmed security incidents."
                )
            else:
                st.success("No unusual patterns were flagged in these records.")

            st.subheader("Record-level results")
            st.dataframe(results, use_container_width=True)

            st.subheader("Prediction distribution")
            counts = results["prediction"].value_counts()
            fig, ax = plt.subplots()
            counts.plot(kind="bar", ax=ax)
            ax.set_xlabel("Model result")
            ax.set_ylabel("Number of records")
            ax.set_title("Normal-pattern vs unusual-pattern records")
            plt.xticks(rotation=15, ha="right")
            st.pyplot(fig)
            plt.close(fig)

            csv_bytes = results.to_csv(index=False).encode("utf-8")
            st.download_button(
                "Download analysis results",
                data=csv_bytes,
                file_name="smartshield_analysis_results.csv",
                mime="text/csv"
            )

            st.caption(
                "Anomaly score is a model output, not an attack probability. "
                "Investigate flagged records using trusted security tools and context."
            )

    except ValueError as exc:
        st.error(str(exc))
    except Exception as exc:
        st.error(f"Something went wrong while analyzing the file: {exc}")

st.divider()
st.caption("SmartShield | Beginner-friendly ML capstone prototype")
