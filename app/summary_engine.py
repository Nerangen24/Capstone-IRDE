def generate_summary(resource_id: str, violations: list, risk_score: float, trend: dict):

    if not violations:
        return f"Resource {resource_id} is operating within defined intent. No risks detected."

    severity = (
    "HIGH" if risk_score > 70
    else "MEDIUM" if risk_score > 40
    else "LOW"
    )
    trend_text = trend.get("trend", "unknown")

    return (
        f"Resource {resource_id} is deviating from its declared intent. "
        f"Detected {len(violations)} violation(s) with {severity} risk level. "
        f"Drift trend is '{trend_text}', indicating potential governance issues. "
        f"Recommended to review runtime behavior and enforce corrective actions."
    )
