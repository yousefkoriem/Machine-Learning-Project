"""Dashboard page: overview KPIs, held-out test metrics, and session inference stats."""

import streamlit as st

from config import CONFIG
from utils.model_loader import (
    TABLES_DIR,
    get_active_threshold,
    get_artifact_status,
    load_csv_if_exists,
    load_metadata,
)
from utils.theme import apply_custom_theme, render_hero

st.set_page_config(page_title=f"Dashboard | {CONFIG.app_title}", page_icon="📊", layout="wide")
apply_custom_theme()
render_hero(
    "📊 Fraud Detection Dashboard",
    "Live session telemetry, deployed model card, and untouched 20% test-set KPIs",
)

status = get_artifact_status(CONFIG)
metadata = load_metadata(CONFIG.model_metadata_path)
test_metrics_df = load_csv_if_exists(TABLES_DIR / "final_test_metrics.csv")

# Session-level inference counters
st.subheader("Live Session Inference Summary")
total_analyzed = st.session_state.get("session_total_tx", 0)
total_fraud = st.session_state.get("session_fraud_tx", 0)
total_legit = total_analyzed - total_fraud
fraud_rate = (total_fraud / total_analyzed * 100) if total_analyzed > 0 else 0.0

s1, s2, s3, s4 = st.columns(4)
s1.metric("Total Analyzed Transactions", f"{total_analyzed:,}")
s2.metric("Fraudulent Detected", f"{total_fraud:,}")
s3.metric("Legitimate Transactions", f"{total_legit:,}")
s4.metric("Session Fraud Rate", f"{fraud_rate:.2f}%")

st.divider()

if not status["Model"] or not metadata:
    st.info(
        "No exported model metadata found yet. Execute Sections 01–14 of "
        "`notebooks/PaySim_Fraud_Detection.ipynb` to export `final_fraud_model.joblib` and "
        "`model_metadata.json`."
    )
else:
    st.subheader("Deployed Model Card")
    active_thr = get_active_threshold(CONFIG, metadata)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Selected Experiment", metadata.get("experiment_name", "N/A"))
    m2.metric("Imbalance Strategy", metadata.get("imbalance_technique", "N/A"))
    m3.metric("Calibration", metadata.get("calibration_method", "N/A"))
    m4.metric("Active Threshold", f"{active_thr:.2f}")

    opt = metadata.get("test_metrics_optimal_threshold", {})
    if opt:
        st.subheader("Held-Out 20% Test Set Performance (Optimal Threshold)")
        k1, k2, k3, k4, k5 = st.columns(5)
        k1.metric("PR-AUC", f"{opt.get('pr_auc', 0.0):.4f}")
        k2.metric("ROC-AUC", f"{opt.get('roc_auc', 0.0):.4f}")
        k3.metric("F1-Score", f"{opt.get('f1', 0.0):.4f}")
        k4.metric("Recall", f"{opt.get('recall', 0.0):.4f}")
        k5.metric("Precision", f"{opt.get('precision', 0.0):.4f}")

    if test_metrics_df is not None:
        st.subheader("Default (0.50) vs. Optimal Threshold Comparison")
        st.dataframe(test_metrics_df, use_container_width=True)
