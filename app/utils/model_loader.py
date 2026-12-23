"""Cached loading helpers for trained models, metadata, and explainers."""

import json
from pathlib import Path
from typing import Any

import joblib
import streamlit as st

from config import AppConfig


def get_artifact_status(config: AppConfig) -> dict[str, bool]:
    """Check whether exported notebook artifacts exist on disk."""
    return {
        "Model": config.model_path.exists(),
        "Metadata": config.model_metadata_path.exists(),
        "Experiments": config.experiment_results_path.exists(),
        "SHAP Explainer": config.explainer_path.exists(),
    }


@st.cache_resource(show_spinner="Loading fraud detection model...")
def load_model(model_path: Path) -> Any:
    if not model_path.exists():
        return None
    return joblib.load(model_path)


@st.cache_data
def load_metadata(metadata_path: Path) -> dict[str, Any]:
    if not metadata_path.exists():
        return {}
    with metadata_path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


@st.cache_resource(show_spinner="Loading SHAP explainer...")
def load_explainer(explainer_path: Path) -> Any:
    if not explainer_path.exists():
        return None
    return joblib.load(explainer_path)
