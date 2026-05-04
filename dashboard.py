import streamlit as st
import requests
import time
import pandas as pd

st.set_page_config(layout="wide")

BASE_URL = "http://127.0.0.1:8000"
RESOURCE_ID = "vm-sales-01"

headers = {
    "x-api-key": "dev-secret-key",
    "x-tenant-id": "tenant-a"
}

st.title("⚡ IRDE – Real-Time Drift Monitoring")

# 🔔 Notification memory
if "last_violations" not in st.session_state:
    st.session_state.last_violations = []

placeholder = st.empty()

while True:
    with placeholder.container():

        # ===== Drift Status =====
        drift = requests.get(
            f"{BASE_URL}/drift/{RESOURCE_ID}", headers=headers
        ).json()

        current = drift.get("violations", [])
        previous = st.session_state.last_violations

        # 🔥 detect new violations
        new_violations = [v for v in current if v not in previous]

        # 🔔 show popup notifications
        for v in new_violations:
            st.toast(f"🚨 {v}", icon="⚠️")

        st.session_state.last_violations = current

        # ===== Status UI =====
        if drift.get("status") == "intent_violation":
            st.error("🚨 STATUS: VIOLATION")
        else:
            st.success("✅ STATUS: COMPLIANT")

        st.write("### Violations:", current)

        # ===== Graph =====
        res = requests.get(
            f"{BASE_URL}/usage-history/{RESOURCE_ID}", headers=headers
        )
        data = res.json()

        if data:
            df = pd.DataFrame(data)

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("📈 Runtime Trend")
                st.line_chart(df["runtime_hours"])

            with col2:
                st.subheader("📊 CPU Utilization Trend")
                st.line_chart(df["avg_cpu_utilization"])

    time.sleep(2)