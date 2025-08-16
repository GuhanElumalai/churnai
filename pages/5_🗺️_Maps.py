import streamlit as st
import pandas as pd
import pydeck as pdk
from churnai.utils import safe_section
import numpy as np

st.set_page_config(page_title="Maps", page_icon="🗺️", layout="wide")
st.title("🗺️ Geospatial Insights")

df = st.session_state.get("transactions")
if df is None:
    st.warning("Please upload data first (📂 Upload Data).")
    st.stop()

if not {'lat','lon'}.issubset(df.columns):
    st.info("No lat/lon columns found. Add `lat` and `lon` for map visualizations.")
    st.stop()

with safe_section("Scatter + Revenue Radius"):
    df2 = df.copy()
    df2['radius'] = (df2['amount'].clip(lower=1).astype(float) ** 0.5) * 200
    layer = pdk.Layer(
        "ScatterplotLayer",
        data=df2,
        get_position='[lon, lat]',
        get_radius='radius',
        pickable=True,
    )
    view_state = pdk.ViewState(latitude=float(df2['lat'].mean()), longitude=float(df2['lon'].mean()), zoom=3)
    st.pydeck_chart(pdk.Deck(layers=[layer], initial_view_state=view_state, tooltip={"text":"${amount}"}))
