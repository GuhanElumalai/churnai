import streamlit as st
import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX
from churnai.data import aggregate_daily
from churnai.utils import safe_section
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="Forecast", page_icon="📈", layout="wide")
st.title("📈 Sales Forecast (SARIMAX Baseline)")

# Get uploaded transactions
df = st.session_state.get("transactions")
if df is None:
    st.warning("Please upload data first (📂 Upload Data).")
    st.stop()

# Aggregate daily sales
with safe_section("Aggregate Daily"):
    daily = aggregate_daily(df)
    st.dataframe(daily.tail(10))

# Fit & Forecast
with safe_section("Fit & Forecast"):
    # Prepare data for SARIMAX
    daily = daily.set_index("date").asfreq("D").fillna(0)
    y = daily["sales"]

    # Fit SARIMAX model
    try:
        model = SARIMAX(
            y,
            order=(1, 1, 1),
            seasonal_order=(1, 1, 1, 12),
            enforce_stationarity=False,
            enforce_invertibility=False
        )
        res = model.fit(disp=False)

        # Forecast
        steps = st.slider("Forecast horizon (days)", 7, 90, 30)
        fc = res.get_forecast(steps=steps)
        fc_df = fc.summary_frame()

        # Plot
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(y.index, y, label="Historical Sales", color="blue")
        ax.plot(fc_df.index, fc_df["mean"], label="Forecast", color="orange")
        ax.fill_between(fc_df.index, fc_df["mean_ci_lower"], fc_df["mean_ci_upper"],
                        color="orange", alpha=0.2, label="Confidence Interval")
        ax.legend()
        ax.set_title("Sales Forecast")
        ax.set_xlabel("Date")
        ax.set_ylabel("Sales")

        st.pyplot(fig)

    except Exception as e:
        st.error(f"Model failed to fit: {e}")
