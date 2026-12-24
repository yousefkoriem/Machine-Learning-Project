"""Batch CSV Prediction page with validation, Plotly summary charts, and CSV download."""

import pandas as pd
import streamlit as st

from config import CONFIG
from utils.charts import plot_batch_summary
from utils.model_loader import (
    get_active_threshold,
    load_csv_if_exists,
    load_metadata,
    load_model,
)
from utils.preprocessing import (
    RAW_REQUIRED_COLUMNS,
    engineer_features,
    validate_raw_dataframe,
)
from utils.theme import apply_custom_theme, render_hero

st.set_page_config(page_title=f"Batch Prediction | {CONFIG.app_title}", page_icon="📁", layout="wide")
apply_custom_theme()
render_hero(
    "📁 Batch Transaction Prediction",
    "Upload a CSV or test on the stratified 1,000-row PaySim sample batch with downloadable results",
)

model = load_model(CONFIG.model_path)
metadata = load_metadata(CONFIG.model_metadata_path)
default_thr = get_active_threshold(CONFIG, metadata)

if model is None:
    st.warning(
        f"Exported model not found at `{CONFIG.model_path}`. Complete and run the notebook "
        "to enable batch scoring."
    )

with st.sidebar:
    st.header("Batch Settings")
    threshold = st.slider(
        "Decision Threshold",
        min_value=0.01,
        max_value=0.99,
        value=float(round(default_thr, 2)),
        step=0.01,
    )
    st.caption(f"Required CSV columns: `{', '.join(RAW_REQUIRED_COLUMNS)}` (+ optional `nameDest`).")

col_up, col_sample = st.columns([2, 1])
with col_up:
    uploaded_file = st.file_uploader(
        f"Upload Transactions CSV (max {CONFIG.max_batch_rows:,} rows)",
        type=["csv"],
        disabled=(model is None),
    )
with col_sample:
    st.write("")
    st.write("")
    use_sample = st.button(
        "Load Sample Test Batch (1,000 rows)",
        disabled=(model is None or not CONFIG.sample_batch_path.exists()),
    )

raw_df = None
if uploaded_file is not None:
    raw_df = pd.read_csv(uploaded_file)
elif use_sample:
    raw_df = load_csv_if_exists(CONFIG.sample_batch_path)

if raw_df is not None and model is not None:
    missing_cols = validate_raw_dataframe(raw_df)
    if missing_cols:
        st.error(f"Uploaded CSV is missing required columns: `{missing_cols}`")
    else:
        if len(raw_df) > CONFIG.max_batch_rows:
            st.warning(f"Truncating batch from {len(raw_df):,} to {CONFIG.max_batch_rows:,} rows.")
            raw_df = raw_df.head(CONFIG.max_batch_rows).copy()

        with st.spinner(f"Scoring {len(raw_df):,} transactions..."):
            X_batch = engineer_features(raw_df, feature_names=metadata.get("feature_names"))
            probs = model.predict_proba(X_batch)[:, 1]
            preds = (probs >= threshold).astype(int)

        result_df = raw_df.copy()
        result_df["fraud_probability"] = probs
        result_df["predicted_isFraud"] = preds
        result_df["prediction_label"] = result_df["predicted_isFraud"].map({0: "Legitimate", 1: "Fraud"})

        # Update session counters
        n_total = len(result_df)
        n_fraud = int(result_df["predicted_isFraud"].sum())
        st.session_state["session_total_tx"] = st.session_state.get("session_total_tx", 0) + n_total
        st.session_state["session_fraud_tx"] = st.session_state.get("session_fraud_tx", 0) + n_fraud

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Transactions Scored", f"{n_total:,}")
        k2.metric("Flagged Fraud", f"{n_fraud:,}")
        k3.metric("Legitimate", f"{n_total - n_fraud:,}")
        k4.metric("Flagged Rate", f"{(n_fraud / n_total * 100):.2f}%")

        fig_hist, fig_type = plot_batch_summary(result_df)
        c1, c2 = st.columns(2)
        c1.plotly_chart(fig_hist, use_container_width=True)
        c2.plotly_chart(fig_type, use_container_width=True)

        show_only_fraud = st.checkbox("Show Flagged Fraud Transactions Only", value=False)
        display_df = result_df[result_df["predicted_isFraud"] == 1] if show_only_fraud else result_df
        st.dataframe(display_df.head(500), use_container_width=True)

        csv_bytes = result_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Download Full Predictions CSV",
            data=csv_bytes,
            file_name="paysim_batch_predictions.csv",
            mime="text/csv",
            type="primary",
        )
