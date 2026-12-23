"""Reusable Plotly visualization builders for the Analytics & Dashboard pages."""

import pandas as pd
import plotly.express as px


def plot_experiment_comparison(results_df: pd.DataFrame, metric: str = "pr_auc"):
    """Bar chart comparing experimental configurations (E1-E6) on a chosen metric."""
    return px.bar(
        results_df,
        x="experiment",
        y=metric,
        color="experiment",
        title=f"Experiment Comparison — {metric.upper()}",
    )
