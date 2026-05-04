from fastapi import FastAPI, Depends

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


# ✅ FIX: Block usage if intent not present
@app.post("/usage", dependencies=[Depends(verify_api_key)])
def ingest_usage(usage: UsageSnapshot, tenant_id: str = Depends(get_tenant_id)):

    intent = load_intent(tenant_id, usage.resource_id)

    if not intent:
        return {
            "error": "Intent not defined for this resource",
            "resource_id": usage.resource_id
        }

    save_usage(tenant_id, usage.dict())

    log_event("USAGE_INGESTED", {
        "tenant_id": tenant_id,
        "resource_id": usage.resource_id
    })

    return {"status": "success"}


@app.get("/drift/{resource_id}", dependencies=[Depends(verify_api_key)])
def check_drift(resource_id: str, tenant_id: str = Depends(get_tenant_id)):

    intent = load_intent(tenant_id, resource_id)
    usages = load_usage(tenant_id, resource_id)

    if not intent:
        return {"error": "Intent not found"}

    if not usages:
        return {"error": "No usage data found"}

    # ✅ FIX: evaluate last N records instead of only latest
    recent_usages = usages[-10:]

    all_violations = []
    policy_evals = []

    for u in recent_usages:
        drift = evaluate_intent_vs_usage(intent, u)
        all_violations.extend(drift.get("violations", []))
        policy_evals.extend(drift.get("policy_evaluations", []))

    violations = list(set(all_violations))

    trend = analyze_drift_trend(usages, intent)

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
        "policy_evaluations": policy_evals,
        "trend": trend,
        "confidence": confidence,
        "risk_score": risk_score,
        "executive_summary": summary
    }


@app.get("/health")
def health():
    return {"status": "ok"}