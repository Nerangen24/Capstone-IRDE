import json
from pathlib import Path
from typing import List, Dict
from datetime import date, datetime

USAGE_FILE = Path("intents/usage_store.json")

USAGE_FILE.parent.mkdir(exist_ok=True)
if not USAGE_FILE.exists():
    USAGE_FILE.write_text(json.dumps({}))


def _serialize(data: Dict):
    for key, value in data.items():
        if isinstance(value, (date, datetime)):
            data[key] = value.isoformat()
    return data


def save_usage(tenant_id: str, usage_data: Dict):
    store = json.loads(USAGE_FILE.read_text())

    if tenant_id not in store or not isinstance(store.get(tenant_id), dict):
        store[tenant_id] = {}

    resource_id = usage_data.get("resource_id")

    if resource_id not in store[tenant_id]:
        store[tenant_id][resource_id] = []

    usage_data = _serialize(usage_data)

    store[tenant_id][resource_id].append(usage_data)

    USAGE_FILE.write_text(json.dumps(store, indent=2))


def load_usage(tenant_id: str, resource_id: str) -> List[Dict]:
    store = json.loads(USAGE_FILE.read_text())

    if not isinstance(store.get(tenant_id), dict):
        return []

    return store.get(tenant_id, {}).get(resource_id, [])

def load_all_usage(tenant_id: str, resource_id: str) -> List[Dict]:
    return load_usage(tenant_id, resource_id)
