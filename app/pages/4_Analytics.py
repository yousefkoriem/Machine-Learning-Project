"""Analytics page: interactive Plotly charts for E1-E16 metrics, thresholds & figure gallery."""

import streamlit as st

from config import CONFIG
from utils.charts import (
    plot_efficiency_scatter,
    plot_experiment_comparison,
    plot_threshold_tradeoff,
)
from utils.model_loader import (
    TABLES_DIR,
    get_active_threshold,
    list_saved_figures,
    load_csv_if_exists,
    load_metadata,
)
from utils.theme import apply_custom_theme, render_hero

st.set_page_config(page_title=f"Analytics | {CONFIG.app_title}", page_icon="📈", layout="wide")
apply_custom_theme()
render_hero(
    "📈 Model & Fraud Analytics",
    "Interactive Plotly benchmarks across all 16 experiments (E1–E16), thresholds, and 27 publication figures",
)

exp_df = load_csv_if_exists(CONFIG.experiment_results_path)
thr_df = load_csv_if_exists(TABLES_DIR / "threshold_analysis.csv")
test_df = load_csv_if_exists(TABLES_DIR / "final_test_metrics.csv")
metadata = load_metadata(CONFIG.model_metadata_path)
active_thr = get_active_threshold(CONFIG, metadata)

tab_exp, tab_thr, tab_fig = st.tabs(
    ["Experiment Comparison (E1–E16)", "Threshold & Test Analysis", "Publication Figures Gallery"]
)

with tab_exp:
    if exp_df is None:
        st.info(
            f"Experiment comparison table not found at `{CONFIG.experiment_results_path}`. "
            "Run Sections 07–10 of the notebook to populate interactive charts."
        )
    else:
        metric_options = [
            c for c in ["pr_auc_mean", "f1_mean", "recall_mean", "precision_mean", "roc_auc_mean", "fit_time_sec"]
            if c in exp_df.columns
        ]
        chosen_metric = st.selectbox("Select Metric to Compare", metric_options, index=0)
        st.plotly_chart(plot_experiment_comparison(exp_df, chosen_metric), use_container_width=True)

        if {"fit_time_sec", "pr_auc_mean"}.issubset(exp_df.columns):
            st.plotly_chart(plot_efficiency_scatter(exp_df), use_container_width=True)

        st.subheader("Full 5-Fold Stratified CV Table")
        st.dataframe(exp_df, use_container_width=True)

with tab_thr:
    if thr_df is None:
        st.info("Run Section 12 of the notebook to generate `reports/tables/threshold_analysis.csv`.")
    else:
        st.plotly_chart(plot_threshold_tradeoff(thr_df, active_thr), use_container_width=True)
        st.dataframe(thr_df.sort_values("f1", ascending=False).head(15), use_container_width=True)

    if test_df is not None:
        st.subheader("Final Held-Out 20% Test Set Metrics")
        st.dataframe(test_df, use_container_width=True)

with tab_fig:
    figs = list_saved_figures()
    if not figs:
        st.info("No saved figures found in `reports/figures/` yet.")
    else:
        st.caption(f"Showing {len(figs)} publication figures from `reports/figures/`")
        cols = st.columns(2)
        for idx, fig_path in enumerate(figs):
            with cols[idx % 2]:
                st.image(str(fig_path), caption=fig_path.name, use_container_width=True)
