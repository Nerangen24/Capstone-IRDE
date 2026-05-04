def analyze_drift_trend(usages: list, intent: dict):
    if not usages:
        return {"trend": "unknown"}

    max_runtime = intent.get("allowed_runtime_hours")

    if max_runtime is None:
        return {"trend": "unknown"}

    violations = sum(
        1 for u in usages if u.get("runtime_hours", 0) > max_runtime
    )

    ratio = violations / len(usages)

    if ratio > 0.6:
        return {"trend": "increasing_risk"}
    elif ratio > 0.3:
        return {"trend": "fluctuating"}
    else:
        return {"trend": "stable"}