def calculate_confidence(usages: list):
    if not usages:
        return 0.5

    runtimes = [u.get("runtime_hours", 0) for u in usages]

    variability = len(set(runtimes))

    if variability <= 1:
        return 0.9
    elif variability <= 3:
        return 0.7
    else:
        return 0.5