from app.policies.base_policy import BasePolicy


class RuntimePolicy(BasePolicy):
    name = "runtime-policy"

    def evaluate(self, intent: dict, usage: dict) -> list[dict]:
        results = []

        allowed_runtime = intent.get("allowed_runtime_hours")
        actual_runtime = usage.get("runtime_hours")

        if allowed_runtime is None or actual_runtime is None:
            return results

        if actual_runtime > allowed_runtime:
            results.append({
                "policy": self.name,
                "status": "violation",
                "reason": f"Runtime {actual_runtime}h exceeds allowed {allowed_runtime}h"
            })
        else:
            results.append({
                "policy": self.name,
                "status": "compliant",
                "reason": "Runtime within allowed limit"
            })

        return results
