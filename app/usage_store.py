import json
from pathlib import Path
from typing import List, Dict
from datetime import date, datetime

USAGE_FILE = Path("intents/usage_store.json")

# ✅ Ensure folder + file always exist
USAGE_FILE.parent.mkdir(parents=True, exist_ok=True)

if not USAGE_FILE.exists():
    USAGE_FILE.write_text(json.dumps({}))


def _serialize(data: Dict):
    for key, value in data.items():
        if isinstance(value, (date, datetime)):
            data[key] = value.isoformat()
    return data


def save_usage(tenant_id: str, usage_data: Dict):
    # ✅ SAFE READ
    if not USAGE_FILE.exists():
        store = {}
    else:
        try:
            store = json.loads(USAGE_FILE.read_text())
        except Exception:
            store = {}

    if tenant_id not in store:
        store[tenant_id] = {}

    resource_id = usage_data.get("resource_id")

    if resource_id not in store[tenant_id]:
        store[tenant_id][resource_id] = []

    usage_data = _serialize(usage_data)

    store[tenant_id][resource_id].append(usage_data)

    # keep last 50 entries
    store[tenant_id][resource_id] = store[tenant_id][resource_id][-50:]

    USAGE_FILE.write_text(json.dumps(store, indent=2))


def load_usage(tenant_id: str, resource_id: str) -> List[Dict]:
    if not USAGE_FILE.exists():
        return []

    try:
        store = json.loads(USAGE_FILE.read_text())
    except Exception:
        return []

    return store.get(tenant_id, {}).get(resource_id, [])