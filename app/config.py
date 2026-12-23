"""Application configuration loaded from app/.env."""

from dataclasses import dataclass
from pathlib import Path
import os

from dotenv import load_dotenv

APP_DIR = Path(__file__).resolve().parent
load_dotenv(APP_DIR / ".env")


def _resolve_path(env_key: str, default_rel: str) -> Path:
    raw = os.getenv(env_key, default_rel)
    path = Path(raw)
    return path if path.is_absolute() else (APP_DIR / path).resolve()


def _as_bool(env_key: str, default: bool = False) -> bool:
    return os.getenv(env_key, str(default)).strip().lower() in {"1", "true", "yes", "on"}


def _as_optional_float(env_key: str) -> float | None:
    raw = os.getenv(env_key, "").strip()
    return float(raw) if raw else None


@dataclass(frozen=True)
class AppConfig:
    app_title: str = os.getenv("APP_TITLE", "PaySim Financial Fraud Detection")
    app_env: str = os.getenv("APP_ENV", "development")
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

    model_path: Path = _resolve_path("MODEL_PATH", "../models/artifacts/final_fraud_model.joblib")
    model_metadata_path: Path = _resolve_path("MODEL_METADATA_PATH", "../models/artifacts/model_metadata.json")
    experiment_results_path: Path = _resolve_path(
        "EXPERIMENT_RESULTS_PATH", "../reports/tables/experiment_comparison.csv"
    )
    explainer_path: Path = _resolve_path("EXPLAINER_PATH", "../models/artifacts/shap_explainer.joblib")
    sample_batch_path: Path = _resolve_path("SAMPLE_BATCH_PATH", "../data/processed/sample_transactions.csv")

    decision_threshold_override: float | None = _as_optional_float("DECISION_THRESHOLD_OVERRIDE")
    use_calibrated_probabilities: bool = _as_bool("USE_CALIBRATED_PROBABILITIES", True)
    enable_shap: bool = _as_bool("ENABLE_SHAP", True)
    max_batch_rows: int = int(os.getenv("MAX_BATCH_ROWS", "100000"))
    max_upload_mb: int = int(os.getenv("MAX_UPLOAD_MB", "200"))


CONFIG = AppConfig()
