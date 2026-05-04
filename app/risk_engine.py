def calculate_risk_score(severity: str, confidence: float):

    base = {
        "HIGH": 80,
        "MEDIUM": 50,
        "LOW": 20
    }.get(severity, 20)

    # Reduce slightly with confidence (not too aggressive)
    adjusted = base * (1 - (confidence * 0.3))

    return round(adjusted, 2)