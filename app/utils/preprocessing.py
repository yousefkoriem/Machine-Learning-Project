"""Input validation and feature alignment for inference-time transactions."""

import pandas as pd

TRANSACTION_TYPES = ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]


def validate_transaction_dataframe(df: pd.DataFrame, required_columns: list[str]) -> list[str]:
    """Return a list of missing required columns, if any."""
    return [col for col in required_columns if col not in df.columns]
