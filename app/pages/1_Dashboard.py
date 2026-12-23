"""Dashboard page: overview KPIs, model card, and artifact status."""

import streamlit as st

from config import CONFIG
from utils.model_loader import get_artifact_status, load_metadata

st.set_page_config(page_title=f"Dashboard | {CONFIG.app_title}", page_icon="📊", layout="wide")
st.title("📊 Fraud Detection Dashboard")

status = get_artifact_status(CONFIG)
metadata = load_metadata(CONFIG.model_metadata_path)

if not status["Model"]:
    st.info(
        "No exported model found yet. Complete the notebook experiments and export the final model "
        f"to `{CONFIG.model_path}` to activate live metrics."
    )
else:
    st.json(metadata)
