from app.policies.base_policy import BasePolicy
class RegionPolicy(BasePolicy):
    name = "region-policy"
    def evaluate(self, intent: dict, usage: dict) -> list[dict]:
        results = []
        allowed = intent.get("allowed_regions", [])
        region = usage.get("region")
        if not allowed or not region:
            return results
        if region not in allowed:
            results.append({
                "policy": self.name,
                "status": "violation",
                "reason": f"Region {region} not allowed {allowed}"
            })
        else:
            results.append({
                "policy": self.name,
                "status": "compliant",
                "reason": "Region compliant"
            })
        return results