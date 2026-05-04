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

        # ================= DRIFT =================
        try:
            drift_res = requests.get(
                f"{BASE_URL}/drift/{RESOURCE_ID}",
                headers=headers,
                timeout=2
            )

            if drift_res.status_code != 200:
                st.error(f"Drift API error: {drift_res.status_code}")
                st.text(drift_res.text)
                time.sleep(2)
                continue

            drift = drift_res.json()

        except Exception as e:
            st.error(f"Drift API failed: {e}")
            time.sleep(2)
            continue

        # 🔔 Notification logic
        current = drift.get("violations", [])
        previous = st.session_state.last_violations

        new_violations = [v for v in current if v not in previous]

        for v in new_violations:
            st.toast(f"🚨 {v}", icon="⚠️")

        st.session_state.last_violations = current

        # ================= STATUS =================
        if drift.get("status") == "intent_violation":
            st.error("🚨 STATUS: VIOLATION")
        else:
            st.success("✅ STATUS: COMPLIANT")

        st.write("### Violations:", current)

        # ================= GRAPH =================
        try:
            usage_res = requests.get(
                f"{BASE_URL}/usage-history/{RESOURCE_ID}",
                headers=headers,
                timeout=2
            )

            if usage_res.status_code != 200:
                st.warning("Usage history not available")
                time.sleep(2)
                continue

            data = usage_res.json()

        except Exception as e:
            st.error(f"Usage API failed: {e}")
            time.sleep(2)
            continue

        if not data:
            st.warning("No usage data yet...")
        else:
            df = pd.DataFrame(data)

            # ensure numeric
            df["runtime_hours"] = pd.to_numeric(df["runtime_hours"], errors="coerce")
            df["avg_cpu_utilization"] = pd.to_numeric(df["avg_cpu_utilization"], errors="coerce")

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("📈 Runtime Trend")
                st.line_chart(df["runtime_hours"])

            with col2:
                st.subheader("📊 CPU Utilization Trend")
                st.line_chart(df["avg_cpu_utilization"])

    time.sleep(2)