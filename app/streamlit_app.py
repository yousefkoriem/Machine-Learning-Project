"""Main entry point for the PaySim Financial Fraud Detection Streamlit app."""

import streamlit as st

from config import CONFIG
from utils.model_loader import get_active_threshold, get_artifact_status, load_metadata

st.set_page_config(
    page_title=CONFIG.app_title,
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title(f"🛡️ {CONFIG.app_title}")
st.caption("Class Imbalance Handling in Financial Fraud Detection — PaySim1 Research & Deployment")

st.markdown(
    """
    This interactive inference application consumes the final evidence-selected model pipeline
    exported from `notebooks/PaySim_Fraud_Detection.ipynb` (evaluating **16 controlled experiments**
    across Random Forest, Balanced Random Forest, XGBoost, and LightGBM).

    ### Navigation
    - **1. Dashboard**: Model card, held-out test KPIs, and live session inference counters.
    - **2. Single Prediction**: Score an individual transaction with calibrated risk gauge, risk indicators, and local SHAP drivers.
    - **3. Batch Prediction**: Upload a CSV (or load the stratified sample test batch), inspect batch statistics, and download predictions.
    - **4. Analytics**: Interactive Plotly comparisons across E1–E16, threshold trade-offs, and publication figure gallery.
    - **5. Explainability**: Global feature importance (built-in + permutation) and per-transaction SHAP explanations.
    """
)

st.subheader("Artifact Readiness")
status = get_artifact_status(CONFIG)
cols = st.columns(len(status))
for col, (label, exists) in zip(cols, status.items()):
    col.metric(label, "Ready" if exists else "Pending")

metadata = load_metadata(CONFIG.model_metadata_path)
if metadata:
    active_thr = get_active_threshold(CONFIG, metadata)
    st.success(
        f"Active Model: **{metadata.get('experiment_name', 'N/A')}** "
        f"({metadata.get('tuning_stage', '')}, Calibration: {metadata.get('calibration_method', 'N/A')}, "
        f"Threshold: `{active_thr:.2f}`)"
    )
else:
    st.info(
        "Run Sections 01–14 of `notebooks/PaySim_Fraud_Detection.ipynb` to export the trained model "
        "and populate live predictions. You can already explore saved EDA figures in **Analytics**."
    )

st.divider()
st.subheader("Research Team")
team_cols = st.columns(4)
team_members = [
    ("Yousef Khaled", "ID: 230399"),
    ("Ahmed Maher", "ID: 230429"),
    ("Yousef Rady", "ID: 230400"),
    ("Ahmed Badawy", "Pre-master"),
]
for col, (name, role) in zip(team_cols, team_members):
    col.markdown(f"**{name}**  \n{role}")
