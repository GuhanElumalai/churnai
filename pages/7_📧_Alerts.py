import streamlit as st
import smtplib, ssl
from email.message import EmailMessage
from churnai.utils import safe_section, get_secrets_safe

st.set_page_config(page_title="Alerts", page_icon="📧", layout="wide")
st.title("📧 Intelligent Alerts (Rule-based MVP)")

secrets = get_secrets_safe()
email_cfg = secrets.get("email", {})

with safe_section("Send Test Alert"):
    to = st.text_input("Send test email to:")
    body = st.text_area("Body", "Potential churn spike detected in Region A.")
    if st.button("Send Email"):
        if not all(k in email_cfg for k in ["sender_email","smtp_server","smtp_port","smtp_username","smtp_password"]):
            st.error("Email secrets not configured.")
        else:
            msg = EmailMessage()
            msg["Subject"] = "ChurnAI Alert"
            msg["From"] = email_cfg["sender_email"]
            msg["To"] = to
            msg.set_content(body)
            context = ssl.create_default_context()
            try:
                if email_cfg.get("use_ssl", True):
                    with smtplib.SMTP_SSL(email_cfg["smtp_server"], email_cfg["smtp_port"], context=context) as server:
                        server.login(email_cfg["smtp_username"], email_cfg["smtp_password"])
                        server.send_message(msg)
                else:
                    with smtplib.SMTP(email_cfg["smtp_server"], email_cfg["smtp_port"]) as server:
                        server.starttls(context=context)
                        server.login(email_cfg["smtp_username"], email_cfg["smtp_password"])
                        server.send_message(msg)
                st.success("Email sent!")
            except Exception as e:
                st.error(f"Failed to send: {e}")
