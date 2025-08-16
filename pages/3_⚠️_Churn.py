import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, classification_report
from xgboost import XGBClassifier
import numpy as np
from churnai.utils import safe_section

st.set_page_config(page_title="Churn", page_icon="⚠️", layout="wide")
st.title("⚠️ Churn Prediction (baseline)")

df = st.session_state.get("transactions")
if df is None:
    st.warning("Please upload data first (📂 Upload Data).")
    st.stop()

with safe_section("Engineer Features"):
    # Simple RFM-like features
    df['purchase_date'] = pd.to_datetime(df['purchase_date'])
    ref_date = df['purchase_date'].max()
    feats = df.groupby('customer_id').agg(
        recency=('purchase_date', lambda x: (ref_date - x.max()).days),
        frequency=('customer_id','size'),
        monetary=('amount','sum')
    ).reset_index()
    # Fake churn label: customers with recency > percentile threshold
    thresh = np.percentile(feats['recency'], 70)
    feats['churned'] = (feats['recency'] > thresh).astype(int)
    st.dataframe(feats.head(50))

with safe_section("Model"):
    X = feats[['recency','frequency','monetary']]
    y = feats['churned']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    model = XGBClassifier(
        max_depth=4, n_estimators=200, learning_rate=0.05, subsample=0.9, colsample_bytree=0.9, eval_metric='logloss'
    )
    model.fit(X_train, y_train)
    preds = model.predict_proba(X_test)[:,1]
    auc = roc_auc_score(y_test, preds)
    st.metric("AUC", f"{auc:.3f}")
    st.text(classification_report(y_test, (preds>0.5).astype(int)))
