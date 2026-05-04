from app.policies.base_policy import BasePolicy


class CpuUtilizationPolicy(BasePolicy):
    name = "cpu-utilization-policy"

    def evaluate(self, intent: dict, usage: dict) -> list[dict]:
        results = []

        expected = intent.get("expected_cpu_utilization")
        actual = usage.get("avg_cpu_utilization")

        if not expected or actual is None:
            return results

        if "<" in expected:
            threshold = int(expected.replace("<", "").replace("%", "").strip())

            if actual < threshold:
                results.append({
                    "policy": self.name,
                    "status": "violation",
                    "reason": f"CPU {actual}% below expected {threshold}%"
                })
            else:
                results.append({
                    "policy": self.name,
                    "status": "compliant",
                    "reason": "CPU within expected range"
                })

        return results