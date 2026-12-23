"""Single Transaction Prediction page."""

import streamlit as st

from config import CONFIG
from utils.model_loader import load_model
from utils.preprocessing import TRANSACTION_TYPES

st.set_page_config(page_title=f"Single Prediction | {CONFIG.app_title}", page_icon="🔍", layout="wide")
st.title("🔍 Single Transaction Prediction")

model = load_model(CONFIG.model_path)
if model is None:
    st.info(
        "Exported model not found yet. Once the final pipeline is saved from the notebook, "
        "this form will compute calibrated fraud probabilities and thresholded decisions."
    )

with st.form("single_tx_form"):
    tx_type = st.selectbox("Transaction Type", TRANSACTION_TYPES)
    amount = st.number_input("Transaction Amount", min_value=0.0, value=1000.0, step=100.0)
    step = st.number_input("Time Step (hours)", min_value=1, value=1, step=1)
    submitted = st.form_submit_button("Predict Fraud Risk", disabled=(model is None))
    if submitted:
        st.success("Inference pipeline will be wired after feature engineering & model export.")
