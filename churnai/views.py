import streamlit as st

def sidebar_brand():
    with st.sidebar:
        st.markdown("""
        # ChurnAI
        Advanced AI Business Analytics
        - CLV
        - Churn
        - Forecast
        - Maps
        - AI Assistant
        """)
        st.caption("MVP build – toggle features page by page")

def show_home():
    st.title("📊 ChurnAI – MVP")
    st.write("Upload transactions and explore CLV, churn, forecasts, and geospatial insights.")
    st.markdown("""
    **Next:** Use the pages on the left to run analyses.
    - Upload Data
    - CLV
    - Churn
    - Forecast
    - Maps
    - AI Assistant
    - Alerts
    """)
