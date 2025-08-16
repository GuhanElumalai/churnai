import streamlit as st
import pandas as pd
from churnai.utils import safe_section, get_secrets_safe

st.set_page_config(page_title="AI Assistant", page_icon="🤖", layout="wide")
st.title("🤖 AI Business Assistant (Gemini)")

secrets = get_secrets_safe()
api_key = secrets.get("gemini", {}).get("api_key")

with safe_section("Ask Questions"):
    prompt = st.text_area("Ask a question about your data or strategy:")
    if st.button("Ask"):
        if not api_key:
            st.warning("Gemini API key not configured in secrets. Showing a stubbed response.")
            st.write("Stub: Based on current trends, focus on retaining top 5% CLV customers.")
        else:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-1.5-flash")
            resp = model.generate_content(prompt)
            st.write(resp.text)
