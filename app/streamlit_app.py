"""Main entry point for the PaySim Financial Fraud Detection Streamlit app."""

import streamlit as st

from config import CONFIG
from utils.model_loader import get_artifact_status

st.set_page_config(
    page_title=CONFIG.app_title,
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title(f"🛡️ {CONFIG.app_title}")
st.markdown(
    """
    End-to-end financial fraud detection system powered by Random Forest / Balanced Random Forest
    trained on the **PaySim1** dataset with controlled class-imbalance handling.

    Use the sidebar to navigate across:
    - **Dashboard**: Model overview, key metrics, and artifact readiness.
    - **Single Prediction**: Score an individual transaction with risk indicators.
    - **Batch Prediction**: Upload a CSV of transactions and download predictions.
    - **Analytics**: Interactive Plotly visualizations of model performance and distributions.
    - **Explainability**: Global feature importance and per-transaction SHAP explanations.
    """
)

st.subheader("Artifact Status")
status = get_artifact_status(CONFIG)
cols = st.columns(len(status))
for col, (label, exists) in zip(cols, status.items()):
    col.metric(label, "Ready" if exists else "Pending")
