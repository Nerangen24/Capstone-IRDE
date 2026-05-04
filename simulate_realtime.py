import requests
import time
import random

BASE_URL = "http://127.0.0.1:8000"

headers = {
    "x-api-key": "dev-secret-key",
    "x-tenant-id": "tenant-a"
}

# ✅ Send intent first
intent_data = {
    "resource_id": "vm-sales-01",
    "expected_runtime_hours": 6,
    "allowed_regions": ["eastus"],
    "max_cpu_utilization": 70
}

res = requests.post(f"{BASE_URL}/intent", json=intent_data, headers=headers)
print("Intent:", res.status_code, res.text)

print("🚀 Starting simulation...")

while True:
    usage_data = {
        "resource_id": "vm-sales-01",
        "date": "2026-05-04",
        "runtime_hours": random.randint(4, 8),
        "avg_cpu_utilization": random.randint(20, 80),
        "region": random.choice(["eastus", "westus"])
    }

    res = requests.post(f"{BASE_URL}/usage", json=usage_data, headers=headers)
    print("Sent:", usage_data, "|", res.status_code)

    time.sleep(1)