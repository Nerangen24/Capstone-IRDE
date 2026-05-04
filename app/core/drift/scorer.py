from datetime import datetime
from typing import Dict, List


# Weight configuration (can be tuned later)
WEIGHTS = {
    "runtime": 0.4,
    "cpu": 0.3,
    "region": 0.3
}


def compute_drift_score(
    violations: List[str],
    usage: Dict,
    intent: Dict
) -> int:
    """
    Computes a normalized drift score (0–100)
    based on magnitude and type of deviation.
    """

    score = 0.0

    # Runtime deviation
    if usage["runtime_hours"] > intent["intent"]["max_daily_runtime_hours"]:
        runtime_diff = (
            usage["runtime_hours"] -
            intent["intent"]["max_daily_runtime_hours"]
        )
        score += min(runtime_diff * 5, 40) * WEIGHTS["runtime"]

    # CPU underutilization
    expected_cpu = int(intent["intent"]["expected_cpu_utilization"].replace("%", ""))
    if usage["avg_cpu_utilization"] < expected_cpu:
        cpu_diff = expected_cpu - usage["avg_cpu_utilization"]
        score += min(cpu_diff * 2, 30) * WEIGHTS["cpu"]

    # Region mismatch
    if usage["region"] not in intent["intent"]["allowed_regions"]:
        score += 30 * WEIGHTS["region"]

    return min(int(score), 100)
