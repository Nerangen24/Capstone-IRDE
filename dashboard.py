import streamlit as st
import requests
import time
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="IRDE Dashboard", layout="wide")

st.title("⚡ IRDE – Real-Time Drift Monitoring")

resource_id = "vm-sales-01"

headers = {
    "x-api-key": "dev-secret-key",
    "x-tenant-id": "tenant-a"
}

if "history" not in st.session_state:
    st.session_state.history = []

if "last_status" not in st.session_state:
    st.session_state.last_status = None

def get_risk_level(score):
    if score >= 70:
        return "HIGH", "red"
    elif score >= 40:
        return "MEDIUM", "orange"
    else:
        return "LOW", "green"

kpi1, kpi2, kpi3 = st.columns(3)
chart_col1, chart_col2 = st.columns(2)

risk_chart = chart_col1.empty()
violation_chart = chart_col2.empty()

summary_box = st.empty()
timestamp_box = st.empty()

st.caption("Dashboard running... updates every 2 seconds")

while True:
    try:
        res = requests.get(
            f"http://127.0.0.1:8000/drift/{resource_id}",
            headers=headers,
            timeout=2
        )

        if res.status_code != 200 or not res.text.strip():
            time.sleep(2)
            continue

        data = res.json()

        status = data.get("status", "unknown")
        violations = data.get("violations", [])
        risk = data.get("risk_score", 0)
        summary = data.get("executive_summary", "")

        now = datetime.now()

        if status != st.session_state.last_status:
            if status == "intent_violation":
                st.toast("🚨 Drift Detected!", icon="🚨")
            else:
                st.toast("✅ System Stable", icon="✅")

            st.session_state.last_status = status

        now = datetime.now()

        st.session_state.history.append({
            "time": now,
            "violations": len(violations),
            "risk": risk
        })

        window_seconds = 30
        st.session_state.history = [h for h in st.session_state.history if (now - h["time"]).total_seconds() <= window_seconds]

        df = pd.DataFrame(st.session_state.history)

        with kpi1:
            if status == "intent_violation":
                st.error("❌ STATUS: VIOLATION")
            else:
                st.success("✅ STATUS: COMPLIANT")

        with kpi2:
            level, color = get_risk_level(risk)
            st.metric("Risk Score", risk)
            st.markdown(f"Level: :{color}[{level}]")

        with kpi3:
            st.metric("Violations", len(violations))

        if not df.empty:
            risk_chart.subheader("📈 Risk (Time-based)")
            risk_chart.line_chart(df.set_index("time")["risk"])

            violation_chart.subheader("🔢 Violations (Time-based)")
            violation_chart.line_chart(df.set_index("time")["violations"])

        summary_box.subheader("🧾 Executive Summary")
        summary_box.write(summary)

        timestamp_box.caption(f"Last updated: {now.strftime('%H:%M:%S')}")

    except requests.exceptions.RequestException:
        st.warning("⚠️ Backend not reachable...")
    except Exception:
        st.warning("⚠️ Temporary issue...")

    time.sleep(2)