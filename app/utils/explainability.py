"""Explainability helpers for local SHAP values across RF, XGBoost, and LightGBM."""

from typing import Any

import numpy as np
import pandas as pd


def compute_local_shap_df(explainer: Any, X_row: pd.DataFrame) -> pd.DataFrame | None:
    """Compute a sorted DataFrame of per-feature SHAP contributions for a single row."""
    if explainer is None or X_row is None or len(X_row) == 0:
        return None

    raw_shap = explainer.shap_values(X_row)
    if isinstance(raw_shap, list):
        shap_vals = np.asarray(raw_shap[1])[0]
    elif getattr(raw_shap, "ndim", 2) == 3:
        shap_vals = np.asarray(raw_shap)[0, :, 1]
    else:
        shap_vals = np.asarray(raw_shap)[0]

    df_shap = pd.DataFrame(
        {
            "feature": X_row.columns.tolist(),
            "value": X_row.iloc[0].values,
            "shap_value": shap_vals,
            "abs_shap": np.abs(shap_vals),
        }
    ).sort_values("abs_shap", ascending=False)
    df_shap["direction"] = np.where(df_shap["shap_value"] >= 0, "Increases Fraud Risk", "Decreases Fraud Risk")
    return df_shap.reset_index(drop=True)
