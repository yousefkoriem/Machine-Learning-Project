"""Single Transaction Prediction page with calibrated risk gauge and local SHAP."""

import pandas as pd
import streamlit as st

from config import CONFIG
from utils.charts import plot_local_shap, plot_probability_gauge
from utils.explainability import compute_local_shap_df
from utils.model_loader import (
    get_active_threshold,
    load_explainer,
    load_metadata,
    load_model,
)
from utils.preprocessing import (
    TRANSACTION_TYPES,
    engineer_features,
    get_risk_indicators,
)
from utils.theme import apply_custom_theme, render_hero

st.set_page_config(page_title=f"Single Prediction | {CONFIG.app_title}", page_icon="🔍", layout="wide")
apply_custom_theme()
render_hero(
    "🔍 Single Transaction Prediction",
    "Real-time calibrated fraud probability gauge, domain risk indicators, and local SHAP attribution",
)

model = load_model(CONFIG.model_path)
metadata = load_metadata(CONFIG.model_metadata_path)
explainer = load_explainer(CONFIG.explainer_path) if CONFIG.enable_shap else None
default_thr = get_active_threshold(CONFIG, metadata)

if model is None:
    st.warning(
        f"Exported model not found at `{CONFIG.model_path}`. Complete and run the notebook "
        "to enable live scoring."
    )

with st.sidebar:
    st.header("Inference Controls")
    threshold = st.slider(
        "Decision Threshold",
        min_value=0.01,
        max_value=0.99,
        value=float(round(default_thr, 2)),
        step=0.01,
        help="Transactions with predicted probability >= threshold are flagged as Fraud.",
    )
    if metadata:
        st.caption(
            f"Calibration: **{metadata.get('calibration_method', 'Uncalibrated')}**  \n"
            f"Optimal F1 Threshold: `{metadata.get('optimal_threshold', 0.50):.2f}`"
        )

with st.form("single_tx_form"):
    c1, c2, c3 = st.columns(3)
    with c1:
        tx_type = st.selectbox("Transaction Type", TRANSACTION_TYPES, index=4)
        amount = st.number_input("Transaction Amount ($)", min_value=0.0, value=450000.0, step=1000.0)
    with c2:
        oldbalance_org = st.number_input("Origin Pre-Transaction Balance ($)", min_value=0.0, value=450000.0, step=1000.0)
        oldbalance_dest = st.number_input("Destination Pre-Transaction Balance ($)", min_value=0.0, value=0.0, step=1000.0)
    with c3:
        hour_of_day = st.slider("Hour of Day (0–23)", min_value=0, max_value=23, value=3)
        dest_is_merchant = st.checkbox("Destination is Merchant (M-prefix)", value=(tx_type == "PAYMENT"))

    submitted = st.form_submit_button("Predict Fraud Risk", type="primary", disabled=(model is None))

if submitted and model is not None:
    raw_tx = {
        "step": hour_of_day,
        "type": tx_type,
        "amount": amount,
        "oldbalanceOrg": oldbalance_org,
        "oldbalanceDest": oldbalance_dest,
        "dest_is_merchant": int(dest_is_merchant),
    }
    X_row = engineer_features(pd.DataFrame([raw_tx]), feature_names=metadata.get("feature_names"))
    prob = float(model.predict_proba(X_row)[0, 1])
    is_fraud = prob >= threshold

    # Update session counters & store last transaction for Explainability page
    st.session_state["session_total_tx"] = st.session_state.get("session_total_tx", 0) + 1
    st.session_state["session_fraud_tx"] = st.session_state.get("session_fraud_tx", 0) + int(is_fraud)
    st.session_state["last_single_raw"] = raw_tx
    st.session_state["last_single_features"] = X_row
    st.session_state["last_single_prob"] = prob

    res_col1, res_col2 = st.columns([1, 1.2])
    with res_col1:
        if is_fraud:
            st.error(f"🚨 **FRAUDULENT TRANSACTION DETECTED** (Probability: `{prob:.2%}` ≥ `{threshold:.2%}`)")
        else:
            st.success(f"✅ **LEGITIMATE TRANSACTION** (Probability: `{prob:.2%}` < `{threshold:.2%}`)")
        st.plotly_chart(plot_probability_gauge(prob, threshold), use_container_width=True)

    with res_col2:
        st.subheader("Domain Risk Indicators")
        for severity, msg in get_risk_indicators(raw_tx):
            if severity == "high":
                st.error(f"**High Risk:** {msg}")
            elif severity == "medium":
                st.warning(f"**Medium Risk:** {msg}")
            else:
                st.info(f"**Low Risk:** {msg}")

    if explainer is not None:
        st.divider()
        st.subheader("Local SHAP Explanation")
        shap_df = compute_local_shap_df(explainer, X_row)
        if shap_df is not None:
            st.plotly_chart(plot_local_shap(shap_df), use_container_width=True)
            with st.expander("View Feature Values & Exact SHAP Contributions"):
                st.dataframe(shap_df, use_container_width=True)
