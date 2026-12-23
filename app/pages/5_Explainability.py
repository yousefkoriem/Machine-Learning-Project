"""Explainability page: global feature importance and local SHAP explanations."""

import streamlit as st

from config import CONFIG
from utils.model_loader import load_explainer

st.set_page_config(page_title=f"Explainability | {CONFIG.app_title}", page_icon="🧠", layout="wide")
st.title("🧠 Model Explainability")

if not CONFIG.enable_shap:
    st.warning("SHAP explanations are disabled via `ENABLE_SHAP=false` in `app/.env`.")
else:
    explainer = load_explainer(CONFIG.explainer_path)
    if explainer is None:
        st.info(
            f"SHAP explainer artifact not found at `{CONFIG.explainer_path}`. "
            "Export it from Section 13–14 of the notebook to view local & global explanations."
        )
