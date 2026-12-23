"""Input validation, leakage-safe feature engineering, and risk indicators."""

from typing import Any

import numpy as np
import pandas as pd

TRANSACTION_TYPES = ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]

DEFAULT_FEATURE_ORDER = [
    "amount",
    "oldbalanceOrg",
    "oldbalanceDest",
    "dest_is_merchant",
    "hour_of_day",
    "hour_sin",
    "hour_cos",
    "log_amount",
    "amount_to_oldbalanceOrg_ratio",
    "amount_to_oldbalanceDest_ratio",
    "orig_balance_zero",
    "dest_balance_zero",
    "amount_exceeds_oldbalanceOrg",
    "type_CASH_IN",
    "type_CASH_OUT",
    "type_DEBIT",
    "type_PAYMENT",
    "type_TRANSFER",
]

RAW_REQUIRED_COLUMNS = ["step", "type", "amount", "oldbalanceOrg", "oldbalanceDest"]


def validate_raw_dataframe(df: pd.DataFrame) -> list[str]:
    """Return missing required raw transaction columns."""
    return [col for col in RAW_REQUIRED_COLUMNS if col not in df.columns]


def engineer_features(
    raw_df: pd.DataFrame,
    feature_names: list[str] | None = None,
) -> pd.DataFrame:
    """Apply the exact Section 05 leakage-safe feature engineering to raw transactions."""
    df = raw_df.copy()

    # Destination account prefix (Customer vs Merchant)
    if "dest_is_merchant" in df.columns:
        dest_is_merchant = df["dest_is_merchant"].astype("int8")
    elif "nameDest" in df.columns:
        dest_is_merchant = (df["nameDest"].astype(str).str[0] == "M").astype("int8")
    else:
        dest_is_merchant = (df["type"].astype(str).str.upper() == "PAYMENT").astype("int8")

    # Cyclical hour-of-day features (avoids raw step > 718 simulator artifact)
    hour_of_day = (df["step"].astype(int) % 24).astype("int8")
    hour_sin = np.sin(2 * np.pi * hour_of_day / 24).astype("float32")
    hour_cos = np.cos(2 * np.pi * hour_of_day / 24).astype("float32")

    amount = df["amount"].astype("float32")
    old_org = df["oldbalanceOrg"].astype("float32")
    old_dest = df["oldbalanceDest"].astype("float32")

    out = pd.DataFrame(index=df.index)
    out["amount"] = amount
    out["oldbalanceOrg"] = old_org
    out["oldbalanceDest"] = old_dest
    out["dest_is_merchant"] = dest_is_merchant
    out["hour_of_day"] = hour_of_day
    out["hour_sin"] = hour_sin
    out["hour_cos"] = hour_cos
    out["log_amount"] = np.log1p(np.maximum(amount, 0.0)).astype("float32")
    out["amount_to_oldbalanceOrg_ratio"] = (amount / (old_org + 1.0)).astype("float32")
    out["amount_to_oldbalanceDest_ratio"] = (amount / (old_dest + 1.0)).astype("float32")
    out["orig_balance_zero"] = (old_org == 0).astype("int8")
    out["dest_balance_zero"] = (old_dest == 0).astype("int8")
    out["amount_exceeds_oldbalanceOrg"] = (amount > old_org).astype("int8")

    tx_type = df["type"].astype(str).str.upper().str.replace("-", "_", regex=False)
    for t in TRANSACTION_TYPES:
        out[f"type_{t}"] = (tx_type == t).astype("int8")

    target_cols = feature_names if feature_names else DEFAULT_FEATURE_ORDER
    for col in target_cols:
        if col not in out.columns:
            out[col] = np.int8(0)
    return out[target_cols]


def get_risk_indicators(tx: dict[str, Any]) -> list[tuple[str, str]]:
    """Return human-readable risk indicators as (severity, message) tuples."""
    indicators: list[tuple[str, str]] = []
    tx_type = str(tx.get("type", "")).upper()
    amount = float(tx.get("amount", 0.0))
    old_org = float(tx.get("oldbalanceOrg", 0.0))
    old_dest = float(tx.get("oldbalanceDest", 0.0))
    hour = int(tx.get("step", 0)) % 24
    is_merchant = bool(tx.get("dest_is_merchant", False))

    if tx_type in {"TRANSFER", "CASH_OUT"}:
        indicators.append(("high", f"High-risk transaction type ({tx_type}): 100% of PaySim fraud occurs in TRANSFER/CASH_OUT."))
    else:
        indicators.append(("low", f"Low-risk transaction type ({tx_type}): 0% historical fraud rate in PaySim1."))

    if amount >= 200_000:
        indicators.append(("high", f"Large transaction amount (${amount:,.2f}) exceeds typical legitimate median ($74,685)."))

    if old_org > 0 and amount >= old_org * 0.95:
        indicators.append(("high", "Transaction drains >=95% of origin pre-transaction balance."))

    if old_dest == 0 and tx_type in {"TRANSFER", "CASH_OUT"}:
        indicators.append(("medium", "Destination account has zero pre-transaction balance (common in mule accounts)."))

    if 0 <= hour <= 6:
        indicators.append(("medium", f"Off-peak transaction hour ({hour:02d}:00), where PaySim fraud rates spike."))

    if is_merchant:
        indicators.append(("low", "Destination is a Merchant account (M-prefix), historically 0% fraud."))

    return indicators
