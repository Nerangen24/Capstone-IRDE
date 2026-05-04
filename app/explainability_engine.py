def enrich_drift_report(drift_report: dict, usage: dict):
    severity = "LOW"
    recommendations = []

    violations = drift_report.get("violations", [])

    for v in violations:
        if "exceeded limit" in v:
            severity = "HIGH"
            recommendations.append(
                "Configure scheduled shutdowns or reduce allowed runtime hours."
            )

        if "below expected" in v:
            if severity != "HIGH":
                severity = "MEDIUM"
            recommendations.append(
                "Consider downsizing the resource or switching to an on-demand model."
            )

        if "not in allowed regions" in v or "unintended region" in v:
            severity = "CRITICAL"
            recommendations.append(
                "Redeploy resource to an approved region to meet compliance requirements."
            )

    if not violations:
        recommendations.append(
            "Resource behavior aligns with declared intent. No action required."
        )

    drift_report["severity"] = severity
    drift_report["recommendations"] = list(set(recommendations))

    return drift_report
