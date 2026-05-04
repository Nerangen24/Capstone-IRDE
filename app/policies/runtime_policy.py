from app.policies.base_policy import BasePolicy
class RuntimePolicy(BasePolicy):
    name = "runtime-policy"
    def evaluate(self, intent: dict, usage: dict) -> list[dict]:
        results = []
        expected = intent.get("expected_runtime_hours")
        actual = usage.get("runtime_hours")
        if expected is None or actual is None:
            return results
        if actual > expected:
            results.append({
                "policy": self.name,
                "status": "violation",
                "reason": f"Runtime {actual}h exceeds expected {expected}h"
            })
        else:
            results.append({
                "policy": self.name,
                "status": "compliant",
                "reason": "Runtime within expected limit"
            })
        return results