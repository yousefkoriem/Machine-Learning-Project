"""Explainability helpers (feature importance and SHAP)."""

from typing import Any
import pandas as pd


def compute_local_explanation(explainer: Any, X_row: pd.DataFrame) -> Any:
    """Placeholder wrapper for per-transaction SHAP explanations."""
    if explainer is None:
        return None
    return explainer(X_row)
