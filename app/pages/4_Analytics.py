"""Analytics page: interactive Plotly charts for E1-E6 metrics and distributions."""

import pandas as pd
import streamlit as st

from config import CONFIG
from utils.charts import plot_experiment_comparison

st.set_page_config(page_title=f"Analytics | {CONFIG.app_title}", page_icon="📈", layout="wide")
st.title("📈 Model & Fraud Analytics")

if not CONFIG.experiment_results_path.exists():
    st.info(
        f"Experiment results table not found at `{CONFIG.experiment_results_path}`. "
        "Run Sections 07–12 of the notebook to populate interactive analytics."
    )
else:
    df = pd.read_csv(CONFIG.experiment_results_path)
    st.dataframe(df, use_container_width=True)
    if {"experiment", "pr_auc"}.issubset(df.columns):
        st.plotly_chart(plot_experiment_comparison(df, "pr_auc"), use_container_width=True)
