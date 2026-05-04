from app.policies.runtime_policy import RuntimePolicy
from app.policies.cpu_policy import CpuUtilizationPolicy
from app.policies.region_policy import RegionPolicy
POLICIES = [
    RuntimePolicy(),
    CpuUtilizationPolicy(),
    RegionPolicy()
]
def evaluate_intent_vs_usage(intent: dict, usage: dict) -> dict:
    policy_results = []
    violations = []
    for policy in POLICIES:
        results = policy.evaluate(intent, usage)
        for result in results:
            policy_results.append(result)
            if result["status"] == "violation":
                violations.append(result["reason"])
    return {
        "policy_evaluations": policy_results,
        "violations": list(set(violations))
    }
