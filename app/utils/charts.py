"""Reusable vibrant interactive Plotly visualization builders for the Streamlit app."""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

FAMILY_COLORS = {
    "XGBoost": "#6366f1",
    "LightGBM": "#ec4899",
    "Random Forest": "#10b981",
    "Balanced Random Forest": "#f59e0b",
}

CHART_LAYOUT = dict(
    paper_bgcolor="rgba(255,255,255,0.92)",
    plot_bgcolor="rgba(248,250,252,0.85)",
    font=dict(family="Inter, Segoe UI, sans-serif", color="#0f172a"),
    title_font=dict(size=16, color="#1e1b4b"),
)


def plot_probability_gauge(probability: float, threshold: float) -> go.Figure:
    """Interactive vibrant fraud probability gauge with active threshold marker."""
    color = "#f43f5e" if probability >= threshold else "#10b981"
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=probability * 100,
            number={"suffix": "%", "valueformat": ".2f", "font": {"color": color, "size": 42}},
            title={"text": "Estimated Fraud Risk (%)", "font": {"size": 16, "color": "#1e1b4b"}},
            gauge={
                "axis": {"range": [0, 100], "tickcolor": "#64748b"},
                "bar": {"color": color, "thickness": 0.72},
                "bgcolor": "#ffffff",
                "steps": [
                    {"range": [0, threshold * 50], "color": "#d1fae5"},
                    {"range": [threshold * 50, threshold * 100], "color": "#fef3c7"},
                    {"range": [threshold * 100, 100], "color": "#ffe4e6"},
                ],
                "threshold": {
                    "line": {"color": "#312e81", "width": 4},
                    "thickness": 0.88,
                    "value": threshold * 100,
                },
            },
        )
    )
    fig.update_layout(height=310, margin=dict(l=20, r=20, t=55, b=10), **CHART_LAYOUT)
    return fig


def plot_experiment_comparison(results_df: pd.DataFrame, metric: str = "pr_auc_mean") -> go.Figure:
    """Horizontal bar chart comparing all experiments on a selected metric."""
    sorted_df = results_df.sort_values(metric, ascending=True)
    fig = px.bar(
        sorted_df,
        x=metric,
        y="experiment",
        color="model_family" if "model_family" in sorted_df.columns else None,
        color_discrete_map=FAMILY_COLORS,
        orientation="h",
        text=sorted_df[metric].map(lambda v: f"{v:.4f}"),
        title=f"Experiment Comparison — {metric.replace('_', ' ').upper()}",
    )
    fig.update_traces(textposition="outside", marker_line_width=0)
    fig.update_layout(
        height=540,
        xaxis_title="Score",
        yaxis_title="Experiment",
        margin=dict(l=20, r=50, t=55, b=20),
        **CHART_LAYOUT,
    )
    return fig


def plot_efficiency_scatter(results_df: pd.DataFrame) -> go.Figure:
    """Scatter plot of PR-AUC vs. average training time per fold."""
    fig = px.scatter(
        results_df,
        x="fit_time_sec",
        y="pr_auc_mean",
        color="model_family" if "model_family" in results_df.columns else None,
        color_discrete_map=FAMILY_COLORS,
        size="f1_mean" if "f1_mean" in results_df.columns else None,
        size_max=26,
        hover_name="experiment",
        title="PR-AUC vs. Mean Fold Training Time (Seconds)",
    )
    fig.update_layout(height=430, xaxis_title="Mean Fit Time (sec)", yaxis_title="5-Fold CV PR-AUC", **CHART_LAYOUT)
    return fig


def plot_threshold_tradeoff(threshold_df: pd.DataFrame, active_threshold: float) -> go.Figure:
    """Interactive Precision / Recall / F1 vs. Decision Threshold curve."""
    fig = go.Figure()
    for col, name, color in [
        ("precision", "Precision", "#6366f1"),
        ("recall", "Recall", "#f43f5e"),
        ("f1", "F1-Score", "#10b981"),
    ]:
        if col in threshold_df.columns:
            fig.add_trace(
                go.Scatter(
                    x=threshold_df["threshold"],
                    y=threshold_df[col],
                    mode="lines",
                    name=name,
                    line=dict(width=3, color=color),
                )
            )

    fig.add_vline(
        x=active_threshold,
        line_dash="dash",
        line_width=2.5,
        line_color="#7c3aed",
        annotation_text=f"Active Thr = {active_threshold:.2f}",
    )
    fig.update_layout(
        title="Precision, Recall & F1-Score vs. Decision Threshold",
        xaxis_title="Decision Threshold",
        yaxis_title="Score",
        yaxis_range=[0, 1.05],
        height=430,
        **CHART_LAYOUT,
    )
    return fig


def plot_local_shap(shap_df: pd.DataFrame, top_n: int = 12) -> go.Figure:
    """Horizontal bar chart of top local SHAP feature contributions."""
    top_df = shap_df.head(top_n).sort_values("abs_shap", ascending=True)
    fig = px.bar(
        top_df,
        x="shap_value",
        y="feature",
        color="direction",
        orientation="h",
        color_discrete_map={
            "Increases Fraud Risk": "#f43f5e",
            "Decreases Fraud Risk": "#10b981",
        },
        hover_data=["value"],
        title=f"Top {top_n} Local SHAP Feature Drivers",
    )
    fig.update_layout(
        height=440,
        xaxis_title="SHAP Value (Impact on Fraud Log-Odds)",
        yaxis_title="Feature",
        margin=dict(l=20, r=80, t=55, b=20),
        **CHART_LAYOUT,
    )
    return fig


def plot_global_importance(imp_df: pd.DataFrame, col: str = "perm_importance_mean") -> go.Figure:
    """Horizontal bar chart of global feature importance."""
    plot_col = col if col in imp_df.columns else "builtin_importance"
    sorted_df = imp_df.sort_values(plot_col, ascending=True)
    fig = px.bar(
        sorted_df,
        x=plot_col,
        y="feature",
        color=plot_col,
        color_continuous_scale="Turbo",
        orientation="h",
        text=sorted_df[plot_col].map(lambda v: f"{v:.4f}"),
        title=f"Global Feature Importance ({plot_col.replace('_', ' ').title()})",
    )
    fig.update_traces(textposition="outside", cliponaxis=False)
    fig.update_layout(
        height=520,
        xaxis_title="Importance",
        yaxis_title="Feature",
        coloraxis_showscale=False,
        margin=dict(l=20, r=90, t=55, b=20),
        **CHART_LAYOUT,
    )
    return fig


def plot_batch_summary(pred_df: pd.DataFrame) -> tuple[go.Figure, go.Figure]:
    """Return (probability histogram, fraud-by-type bar chart) for batch predictions."""
    fig_hist = px.histogram(
        pred_df,
        x="fraud_probability",
        color="prediction_label",
        nbins=40,
        color_discrete_map={"Legitimate": "#6366f1", "Fraud": "#f43f5e"},
        title="Batch Predicted Fraud Probability Distribution",
    )
    fig_hist.update_layout(height=370, xaxis_title="Predicted Fraud Probability", yaxis_title="Count", **CHART_LAYOUT)

    if "type" in pred_df.columns:
        by_type = pred_df.groupby(["type", "prediction_label"]).size().reset_index(name="count")
        fig_type = px.bar(
            by_type,
            x="type",
            y="count",
            color="prediction_label",
            barmode="group",
            color_discrete_map={"Legitimate": "#6366f1", "Fraud": "#f43f5e"},
            title="Predicted Outcomes by Transaction Type",
        )
        fig_type.update_layout(height=370, xaxis_title="Transaction Type", yaxis_title="Count", **CHART_LAYOUT)
    else:
        counts = pred_df["prediction_label"].value_counts().reset_index()
        counts.columns = ["prediction_label", "count"]
        fig_type = px.pie(
            counts,
            names="prediction_label",
            values="count",
            color="prediction_label",
            color_discrete_map={"Legitimate": "#6366f1", "Fraud": "#f43f5e"},
            title="Predicted Class Split",
        )
        fig_type.update_layout(height=370, **CHART_LAYOUT)

    return fig_hist, fig_type
