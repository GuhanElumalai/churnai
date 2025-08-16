import streamlit as st
from churnai.utils import get_secrets_safe
from churnai.views import sidebar_brand, show_home

st.set_page_config(page_title="ChurnAI", page_icon="📈", layout="wide")

sidebar_brand()
show_home()
