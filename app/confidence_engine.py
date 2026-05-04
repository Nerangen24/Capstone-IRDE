def calculate_confidence(violations: list, trend: str):
    base = 0.5

    if len(violations) >= 2:
        base += 0.2

    if trend in ["increasing_risk", "fluctuating"]:
        base += 0.2

    return min(round(base, 2), 0.95)