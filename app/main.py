from fastapi import FastAPI, Depends
import os

app = FastAPI(title="IRDE – Intent-Aware Drift Engine")

from app.intent_model import ResourceIntent
from app.intent_store import save_intent, load_intent

from app.usage_model import UsageSnapshot
from app.usage_store import save_usage, load_usage

from app.drift_engine import evaluate_intent_vs_usage

from app.security import verify_api_key
from app.tenant import get_tenant_id

from app.trend_engine import analyze_drift_trend
from app.confidence_engine import calculate_confidence
from app.risk_engine import calculate_risk_score
from app.summary_engine import generate_summary

from app.audit_logger import log_event


@app.post("/intent", dependencies=[Depends(verify_api_key)])
def define_intent(resource_intent: ResourceIntent, tenant_id: str = Depends(get_tenant_id)):
    save_intent(tenant_id, resource_intent.resource_id, resource_intent.dict())

    log_event("INTENT_CREATED", {
        "tenant_id": tenant_id,
        "resource_id": resource_intent.resource_id
    })

    return {"status": "success"}


@app.post("/usage", dependencies=[Depends(verify_api_key)])
def ingest_usage(usage: UsageSnapshot, tenant_id: str = Depends(get_tenant_id)):

    # 1. Store usage
    save_usage(tenant_id, usage.dict())

    # 2. Load intent
    intent = load_intent(tenant_id, usage.resource_id)

    if not intent:
        return {
            "resource_id": usage.resource_id,
            "status": "no_intent_defined"
        }

    # 3. Evaluate drift immediately
    drift = evaluate_intent_vs_usage(intent, usage.dict())
    violations = drift.get("violations", [])

    # 4. Trend analysis
    usages = load_usage(tenant_id, usage.resource_id)
    trend = analyze_drift_trend(usages, intent)

    # 5. Confidence score
    confidence = calculate_confidence(
        violations,
        trend.get("trend", "unknown")
    )

    # 6. Risk score
    risk_score = calculate_risk_score(
        "HIGH" if violations else "LOW",
        confidence
    )

    # 7. Summary
    summary = generate_summary(
        usage.resource_id,
        violations,
        risk_score,
        trend
    )

    # 8. Logging
    log_event("REALTIME_EVALUATED", {
        "tenant_id": tenant_id,
        "resource_id": usage.resource_id,
        "violations": violations,
        "risk_score": risk_score
    })

    # 9. Return evaluated result (IMPORTANT)
    return {
        "resource_id": usage.resource_id,
        "status": "intent_violation" if violations else "compliant",
        "violations": violations,
        "policy_evaluations": drift.get("policy_evaluations", []),
        "trend": trend,
        "confidence": confidence,
        "risk_score": risk_score,
        "executive_summary": summary
    }


@app.get("/drift/{resource_id}", dependencies=[Depends(verify_api_key)])
def check_drift(resource_id: str, tenant_id: str = Depends(get_tenant_id)):

    intent = load_intent(tenant_id, resource_id)
    usages = load_usage(tenant_id, resource_id)

    if not intent:
        return {"error": "Intent not found"}

    if not usages:
        return {"error": "No usage data found"}

    latest_usage = usages[-1]

    drift = evaluate_intent_vs_usage(intent, latest_usage)

    trend = analyze_drift_trend(usages, intent)

    violations = drift.get("violations", [])

    confidence = calculate_confidence(
        violations,
        trend.get("trend", "unknown")
    )

    risk_score = calculate_risk_score(
        "HIGH" if violations else "LOW",
        confidence
    )

    summary = generate_summary(
        resource_id,
        violations,
        risk_score,
        trend
    )

    log_event("DRIFT_EVALUATED", {
        "tenant_id": tenant_id,
        "resource_id": resource_id,
        "violations": violations,
        "risk_score": risk_score
    })

    return {
        "resource_id": resource_id,
        "status": "intent_violation" if violations else "compliant",
        "violations": violations,
        "policy_evaluations": drift.get("policy_evaluations", []),
        "trend": trend,
        "confidence": confidence,
        "risk_score": risk_score,
        "executive_summary": summary
    }


@app.get("/health")
def health():
    return {"status": "ok"}