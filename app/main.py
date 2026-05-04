from fastapi import FastAPI, Depends

from app.storage_cleanup import reset_storage
from app.intent_model import ResourceIntent
from app.intent_store import save_intent, load_intent
from app.usage_model import UsageSnapshot
from app.usage_store import save_usage, load_usage
from app.drift_engine import evaluate_intent_vs_usage
from app.security import verify_api_key
from app.tenant import get_tenant_id

# 🔥 reset only for demo
reset_storage()

app = FastAPI(title="IRDE – Intent-Aware Drift Engine")


@app.post("/intent", dependencies=[Depends(verify_api_key)])
def define_intent(resource_intent: ResourceIntent, tenant_id: str = Depends(get_tenant_id)):
    save_intent(tenant_id, resource_intent.resource_id, resource_intent.dict())
    return {"status": "success"}


@app.post("/usage", dependencies=[Depends(verify_api_key)])
def ingest_usage(usage: UsageSnapshot, tenant_id: str = Depends(get_tenant_id)):
    intent = load_intent(tenant_id, usage.resource_id)

    if not intent:
        return {"error": "Intent not defined"}

    save_usage(tenant_id, usage.dict())
    return {"status": "success"}


@app.get("/drift/{resource_id}", dependencies=[Depends(verify_api_key)])
def check_drift(resource_id: str, tenant_id: str = Depends(get_tenant_id)):
    intent = load_intent(tenant_id, resource_id)
    usages = load_usage(tenant_id, resource_id)

    if not intent:
        return {"error": "Intent not found"}

    if not usages:
        return {"error": "No usage data"}

    latest_usage = usages[-1]

    drift = evaluate_intent_vs_usage(intent, latest_usage)

    violations = drift.get("violations", [])

    return {
        "resource_id": resource_id,
        "status": "intent_violation" if violations else "compliant",
        "violations": violations,
        "policy_evaluations": drift.get("policy_evaluations", [])
    }


# ✅ IMPORTANT: Needed for graph + dashboard
@app.get("/usage-history/{resource_id}", dependencies=[Depends(verify_api_key)])
def usage_history(resource_id: str, tenant_id: str = Depends(get_tenant_id)):
    usages = load_usage(tenant_id, resource_id)
    return usages


@app.get("/health")
def health():
    return {"status": "ok"}