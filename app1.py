import streamlit as st
import pandas as pd
import numpy as np

# Page Config
st.set_page_config(page_title="Fraud Risk Dashboard", layout="wide")

st.title("💳 Financial Risk & Fraud Analytics Dashboard (Demo Mode)")

# -----------------------------
# SAMPLE DATA
# -----------------------------

risk_overview = pd.DataFrame({
    "RISK_CATEGORY": ["HIGH", "MEDIUM", "LOW"],
    "TOTAL_CUSTOMERS": [120, 340, 560],
    "TOTAL_TRANSACTIONS": [950, 2100, 4000],
    "TOTAL_AMOUNT": [1250000, 980000, 450000]
})

dates = pd.date_range(start="2024-01-01", periods=20)
fraud_trend = pd.DataFrame({
    "TXN_DATE": dates,
    "FRAUD_AMOUNT": np.random.randint(10000, 50000, size=20)
})

alert_analysis = pd.DataFrame({
    "ALERT_TYPE": ["Velocity", "High Amount", "Location Mismatch", "Multiple Login"],
    "ALERT_COUNT": [120, 200, 85, 60]
})

location_risk = pd.DataFrame({
    "LOCATION": ["Mumbai", "Delhi", "Chennai", "Hyderabad"],
    "RISK_CATEGORY": ["HIGH", "MEDIUM", "LOW", "HIGH"],
    "TOTAL_AMOUNT": [600000, 450000, 200000, 520000]
})

rejections = pd.DataFrame({
    "REJECT_REASON": ["INVALID_AMOUNT", "DUPLICATE_ACCOUNT", "INVALID_RISK_SCORE", "DUPLICATE_ALERT"],
    "REJECTED_COUNT": [25, 15, 8, 12]
})

# -----------------------------
# KPI SECTION
# -----------------------------
st.subheader("📊 Key Risk Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", risk_overview["TOTAL_CUSTOMERS"].sum())
col2.metric("Total Transactions", risk_overview["TOTAL_TRANSACTIONS"].sum())
col3.metric("Total Amount", f"${risk_overview['TOTAL_AMOUNT'].sum():,}")

st.divider()

# -----------------------------
# VISUALS
# -----------------------------
st.subheader("🔴 Risk Distribution")
st.bar_chart(risk_overview.set_index("RISK_CATEGORY")["TOTAL_CUSTOMERS"])

st.subheader("📈 Fraud Trend")
st.line_chart(fraud_trend.set_index("TXN_DATE")["FRAUD_AMOUNT"])

st.subheader("🚨 Alert Analysis")
st.bar_chart(alert_analysis.set_index("ALERT_TYPE")["ALERT_COUNT"])

st.subheader("🌍 Location Risk")
st.dataframe(location_risk)

st.subheader("❌ Data Quality Issues")
st.bar_chart(rejections.set_index("REJECT_REASON")["REJECTED_COUNT"])

st.success("Dashboard Loaded Successfully ✅")
