import json
from pathlib import Path

USAGE_FILE = Path("intents/usage_store.json")

def load_all_usage(tenant_id: str, resource_id: str):
    if not USAGE_FILE.exists():
        return []

    store = json.loads(USAGE_FILE.read_text())
    tenant_usages = store.get(tenant_id, [])

    return [
        u for u in tenant_usages
        if u.get("resource_id") == resource_id
    ]
