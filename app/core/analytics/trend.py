def aggregate_drift_history(usages: list, intent: dict):
    if not usages:
        return {"trend": "unknown", "violation_rate": 0}

    max_runtime = intent.get("allowed_runtime_hours")
    if max_runtime is None:
        return {"trend": "unknown", "violation_rate": 0}

    violations = sum(
        1 for u in usages if u.get("runtime_hours", 0) > max_runtime
    )

    rate = violations / len(usages)

    if rate > 0.6:
        trend = "high-risk"
    elif rate > 0.3:
        trend = "moderate"
    else:
        trend = "stable"

    return {
        "trend": trend,
        "violation_rate": round(rate, 2)
    }