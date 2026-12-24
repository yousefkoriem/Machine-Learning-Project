"""Explainability page: global feature importance & per-transaction SHAP explanations."""

import pandas as pd
import streamlit as st

from config import CONFIG
from utils.charts import plot_global_importance, plot_local_shap
from utils.explainability import compute_local_shap_df
from utils.model_loader import (
    TABLES_DIR,
    load_csv_if_exists,
    load_explainer,
    load_metadata,
    load_model,
)
from utils.preprocessing import engineer_features, get_risk_indicators
from utils.theme import apply_custom_theme, render_hero

st.set_page_config(page_title=f"Explainability | {CONFIG.app_title}", page_icon="🧠", layout="wide")
apply_custom_theme()
render_hero(
    "🧠 Model Explainability",
    "Global permutation & tree importance plus interactive per-transaction SHAP feature drivers",
)

imp_df = load_csv_if_exists(TABLES_DIR / "feature_importance.csv")
metadata = load_metadata(CONFIG.model_metadata_path)
model = load_model(CONFIG.model_path)
explainer = load_explainer(CONFIG.explainer_path) if CONFIG.enable_shap else None

tab_global, tab_local = st.tabs(["Global Feature Importance", "Individual SHAP Explanations"])

with tab_global:
    if imp_df is None:
        st.info("Run Section 13 of the notebook to export `reports/tables/feature_importance.csv`.")
    else:
        imp_choice = st.radio(
            "Importance Method",
            options=[c for c in ["perm_importance_mean", "builtin_importance"] if c in imp_df.columns],
            horizontal=True,
        )
        st.plotly_chart(plot_global_importance(imp_df, imp_choice), use_container_width=True)
        st.dataframe(imp_df, use_container_width=True)

with tab_local:
    if not CONFIG.enable_shap:
        st.warning("SHAP explanations are disabled via `ENABLE_SHAP=false`.")
    elif explainer is None or model is None:
        st.info(
            f"SHAP explainer (`{CONFIG.explainer_path}`) or model not found yet. "
            "Run Sections 13–14 of the notebook to enable interactive per-transaction explanations."
        )
    else:
        source_options = []
        if "last_single_features" in st.session_state:
            source_options.append("Last Single Prediction")
        sample_df = load_csv_if_exists(CONFIG.sample_batch_path)
        if sample_df is not None:
            source_options.append("Sample Test Batch Row")

        if not source_options:
            st.info("Score a transaction in **Single Prediction** or export `sample_transactions.csv` to inspect SHAP explanations.")
        else:
            source = st.radio("Transaction Source", source_options, horizontal=True)
            if source == "Last Single Prediction":
                X_row = st.session_state["last_single_features"]
                raw_tx = st.session_state["last_single_raw"]
                prob = st.session_state["last_single_prob"]
            else:
                row_idx = st.number_input("Select Row Index from Sample Batch", min_value=0, max_value=len(sample_df) - 1, value=0)
                raw_tx = sample_df.iloc[int(row_idx)].to_dict()
                X_row = engineer_features(pd.DataFrame([raw_tx]), feature_names=metadata.get("feature_names"))
                prob = float(model.predict_proba(X_row)[0, 1])

            st.metric("Predicted Fraud Probability", f"{prob:.2%}")
            shap_df = compute_local_shap_df(explainer, X_row)
            if shap_df is not None:
                st.plotly_chart(plot_local_shap(shap_df), use_container_width=True)

            st.subheader("Risk Indicators")
            for severity, msg in get_risk_indicators(raw_tx):
                if severity == "high":
                    st.error(f"**High Risk:** {msg}")
                elif severity == "medium":
                    st.warning(f"**Medium Risk:** {msg}")
                else:
                    st.info(f"**Low Risk:** {msg}")
