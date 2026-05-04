def estimate_cost_impact(usage: dict, intent: dict) -> dict:
    """
    Lightweight FinOps cost estimation based on runtime drift.
    No cloud SDKs, no ML — explainable and deterministic.
    """

    # Approximate baseline VM cost (example, explainable in viva)
    hourly_cost_estimate = 0.12  # USD/hour

    actual_runtime = usage.get("runtime_hours", 0)
    intended_runtime = intent.get("intent", {}).get(
        "max_daily_runtime_hours", actual_runtime
    )

    excess_hours = max(0, actual_runtime - intended_runtime)
    excess_cost = round(excess_hours * hourly_cost_estimate, 2)

    if excess_cost > 10:
        risk_level = "HIGH"
    elif excess_cost > 2:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    return {
        "intended_runtime_hours": intended_runtime,
        "actual_runtime_hours": actual_runtime,
        "excess_runtime_hours": excess_hours,
        "estimated_extra_cost_usd_per_day": excess_cost,
        "cost_risk_level": risk_level
    }
