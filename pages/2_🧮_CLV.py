import streamlit as st
import pandas as pd
from lifetimes import BetaGeoFitter, GammaGammaFitter
from churnai.utils import safe_section
import numpy as np

st.set_page_config(page_title="CLV", page_icon="🧮", layout="wide")
st.title("🧮 CLV Analysis (BG/NBD + Gamma-Gamma)")

df = st.session_state.get("transactions")
if df is None:
    st.warning("Please upload data first (📂 Upload Data).")
    st.stop()

with safe_section("Prepare Summary Data"):
    df['purchase_date'] = pd.to_datetime(df['purchase_date'])
    max_date = df['purchase_date'].max()
    summary = df.groupby('customer_id').agg(
        frequency=('customer_id', 'size'),
        recency=('purchase_date', lambda x: (x.max() - x.min()).days),
        T=('purchase_date', lambda x: (max_date - x.min()).days),
        monetary_value=('amount', 'mean')
    ).reset_index()
    summary['frequency'] = summary['frequency'] - 1
    st.dataframe(summary.head(50))

with safe_section("Fit Models"):
    bgf = BetaGeoFitter(penalizer_coef=0.001)
    try:
        bgf.fit(summary['frequency'], summary['recency'], summary['T'])
        st.success("BG/NBD fitted")
    except Exception as e:
        st.error(f"BG/NBD error: {e}")
        st.stop()

    ggf = GammaGammaFitter(penalizer_coef=0.001)
    try:
        mask = summary['monetary_value'] > 0
        ggf.fit(summary.loc[mask, 'frequency'], summary.loc[mask, 'monetary_value'])
        st.success("Gamma-Gamma fitted")
    except Exception as e:
        st.error(f"Gamma-Gamma error: {e}")
        st.stop()

with safe_section("Predict 12-month CLV"):
    t = 365
    summary['pred_purchases'] = bgf.conditional_expected_number_of_purchases_up_to_time(
        t, summary['frequency'], summary['recency'], summary['T']
    )
    summary['pred_monetary'] = ggf.conditional_expected_average_profit(
        summary['frequency'], summary['monetary_value']
    )
    summary['clv_12m'] = summary['pred_purchases'] * summary['pred_monetary']
    st.dataframe(summary[['customer_id','clv_12m','pred_purchases','pred_monetary']].sort_values('clv_12m', ascending=False).head(50))
