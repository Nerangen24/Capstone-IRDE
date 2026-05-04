from app.policies.base_policy import BasePolicy


class RegionPolicy(BasePolicy):
    name = "region-policy"

    def evaluate(self, intent: dict, usage: dict) -> list[dict]:
        results = []

        allowed_regions = intent.get("allowed_regions", [])
        actual_region = usage.get("region")

        if not allowed_regions or not actual_region:
            return results

        if actual_region not in allowed_regions:
            results.append({
                "policy": self.name,
                "status": "violation",
                "reason": f"Region {actual_region} not allowed {allowed_regions}"
            })
        else:
            results.append({
                "policy": self.name,
                "status": "compliant",
                "reason": "Region compliant"
            })

        return results