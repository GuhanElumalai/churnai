import streamlit as st
import pandas as pd
from churnai import data
from churnai.utils import safe_section

st.set_page_config(page_title="Upload Data", page_icon="📂", layout="wide")
st.title("📂 Data Upload")

with safe_section("Upload CSV", "📄"):
    uploaded = st.file_uploader("Upload a transactions CSV", type=["csv"])
    if uploaded:
        df = data.read_transactions(uploaded)
        errs = data.validate_transactions(df)
        if errs:
            st.error("\n".join(errs))
        else:
            st.success("Data looks good!")
            st.dataframe(df.head(100))
            st.session_state["transactions"] = df
    else:
        st.info("Need a CSV with columns: customer_id, purchase_date, amount")
