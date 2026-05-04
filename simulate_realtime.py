import requests
import time
import random
from datetime import datetime

URL = "http://127.0.0.1:8000/usage"

headers = {
    "x-api-key": "dev-secret-key",
    "x-tenant-id": "tenant-a"
}

print("🚀 Starting real-time simulation...")

print("⏳ Waiting before sending usage...")
time.sleep(5)

while True:
    runtime = random.choice([4, 5, 6, 7, 8])   # >6 = violation
    region = random.choice(["eastus", "westus"])  # westus = violation

    data = {
        "resource_id": "vm-sales-01",
        "date": datetime.utcnow().date().isoformat(),
        "runtime_hours": runtime,
        "avg_cpu_utilization": random.randint(20, 80),
        "region": region
    }

    try:
        res = requests.post(URL, json=data, headers=headers)
        print("Sent:", data, "| Status:", res.status_code)
    except Exception as e:
        print("Error:", e)

    time.sleep(1)