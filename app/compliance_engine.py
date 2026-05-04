def map_compliance(violations: list[str]) -> dict:
    compliance = {
        "finops": set(),
        "iso27001": set(),
        "soc2": set()
    }

    for v in violations:
        if "exceeded limit" in v or "below expected" in v:
            compliance["finops"].add("cost-inefficiency")

        if "region" in v:
            compliance["iso27001"].add("data-residency-risk")
            compliance["soc2"].add("control-deviation")

    return {k: list(v) for k, v in compliance.items()}
