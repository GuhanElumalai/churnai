from __future__ import annotations
import pandas as pd
import numpy as np
import streamlit as st

REQUIRED = ["customer_id", "purchase_date", "amount"]

def read_transactions(upload) -> pd.DataFrame:
    df = pd.read_csv(upload)
    # Basic normalization
    if "purchase_date" in df.columns:
        df["purchase_date"] = pd.to_datetime(df["purchase_date"], errors="coerce")
    if "amount" in df.columns:
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    return df

def validate_transactions(df: pd.DataFrame) -> list[str]:
    errs = []
    for col in REQUIRED:
        if col not in df.columns:
            errs.append(f"Missing required column: {col}")
    if "purchase_date" in df.columns and df["purchase_date"].isna().all():
        errs.append("All purchase_date values are invalid.")
    if "amount" in df.columns and (df["amount"] <= 0).any():
        errs.append("Amounts must be > 0.")
    return errs

def aggregate_daily(df: pd.DataFrame) -> pd.DataFrame:
    daily = df.groupby(df["purchase_date"].dt.date)["amount"].sum().reset_index(name="sales")
    daily["date"] = pd.to_datetime(daily["purchase_date"])
    daily = daily.drop(columns=["purchase_date"])
    return daily[["date","sales"]]
