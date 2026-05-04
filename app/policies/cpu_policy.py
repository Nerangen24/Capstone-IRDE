from app.policies.base_policy import BasePolicy
class CpuUtilizationPolicy(BasePolicy):
    name = "cpu-utilization-policy"
    def evaluate(self, intent: dict, usage: dict) -> list[dict]:
        results = []
        max_cpu = intent.get("max_cpu_utilization")
        actual = usage.get("avg_cpu_utilization")
        if max_cpu is None or actual is None:
            return results
        if actual > max_cpu:
            results.append({
                "policy": self.name,
                "status": "violation",
                "reason": f"CPU {actual}% exceeds max {max_cpu}%"
            })
        else:
            results.append({
                "policy": self.name,
                "status": "compliant",
                "reason": "CPU within allowed limit"
            })
        return results
