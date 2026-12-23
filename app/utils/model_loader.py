"""Cached loading helpers for trained models, metadata, tables, and explainers."""

import json
from pathlib import Path
from typing import Any

import joblib
import pandas as pd
import streamlit as st

from config import AppConfig

PROJECT_ROOT = Path(__file__).resolve().parents[2]
TABLES_DIR = PROJECT_ROOT / "reports" / "tables"
FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"


def get_artifact_status(config: AppConfig) -> dict[str, bool]:
    """Check whether exported notebook artifacts exist on disk."""
    return {
        "Model": config.model_path.exists(),
        "Metadata": config.model_metadata_path.exists(),
        "Experiments CSV": config.experiment_results_path.exists(),
        "SHAP Explainer": config.explainer_path.exists(),
        "Sample Batch": config.sample_batch_path.exists(),
    }


def get_active_threshold(config: AppConfig, metadata: dict[str, Any]) -> float:
    """Resolve active decision threshold: env override > metadata optimal > 0.50."""
    if config.decision_threshold_override is not None:
        return float(config.decision_threshold_override)
    if metadata and "optimal_threshold" in metadata:
        return float(metadata["optimal_threshold"])
    return 0.50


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


@st.cache_data
def load_csv_if_exists(path: Path) -> pd.DataFrame | None:
    if not path.exists():
        return None
    return pd.read_csv(path)


def list_saved_figures() -> list[Path]:
    if not FIGURES_DIR.exists():
        return []
    return sorted(FIGURES_DIR.glob("*.png"))
