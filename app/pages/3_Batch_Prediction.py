"""Batch CSV Prediction page."""

import streamlit as st

from config import CONFIG
from utils.model_loader import load_model

st.set_page_config(page_title=f"Batch Prediction | {CONFIG.app_title}", page_icon="📁", layout="wide")
st.title("📁 Batch Transaction Prediction")

model = load_model(CONFIG.model_path)
if model is None:
    st.info("Exported model not found yet. Batch inference will activate after model export.")

uploaded_file = st.file_uploader(
    f"Upload CSV (max {CONFIG.max_batch_rows:,} rows)",
    type=["csv"],
    disabled=(model is None),
)
if uploaded_file is not None:
    st.write(f"Uploaded: `{uploaded_file.name}`")
