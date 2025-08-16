import os, toml, pathlib, json, contextlib
import streamlit as st

def get_secrets_safe():
    # Streamlit injects st.secrets; if missing keys, return empty sections
    secrets = {"firebase": {"config": {}, "service_account": {}}, "gemini": {}, "email": {}}
    try:
        if hasattr(st, "secrets"):
            # Streamlit stores as dict-like
            fb = st.secrets.get("firebase", {})
            secrets["firebase"]["config"] = fb.get("config", {})
            secrets["firebase"]["service_account"] = fb.get("service_account", {})
            secrets["gemini"] = st.secrets.get("gemini", {})
            secrets["email"] = st.secrets.get("email", {})
    except Exception:
        pass
    return secrets

def local_cache_dir():
    p = pathlib.Path(".churnai_cache")
    p.mkdir(exist_ok=True)
    return p

@contextlib.contextmanager
def safe_section(title: str, icon: str = "🧩"):
    st.markdown(f"### {icon} {title}")
    with st.container():
        yield
    st.divider()
