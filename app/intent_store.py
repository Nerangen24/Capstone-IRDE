import json
from pathlib import Path
from typing import Optional, Dict, Any
from datetime import datetime
from app.core.intent.versioning import create_new_intent_version

INTENT_FILE = Path("intents/intent_store.json")

def _ensure_file():
    if not INTENT_FILE.exists():
        INTENT_FILE.parent.mkdir(exist_ok=True)
        INTENT_FILE.write_text(json.dumps({}))


def _serialize_datetime(intent_data: Dict[str, Any]) -> Dict[str, Any]:
    if isinstance(intent_data.get("approved_at"), datetime):
        intent_data["approved_at"] = intent_data["approved_at"].isoformat()
    return intent_data


def save_intent(tenant_id: str, resource_id: str, intent_data: Dict[str, Any]):
    _ensure_file()

    store = json.loads(INTENT_FILE.read_text())
    store.setdefault(tenant_id, {})

    # 🔹 Fix datetime serialization BEFORE versioning
    intent_data = _serialize_datetime(intent_data)

    existing_intent = store[tenant_id].get(resource_id)

    versioned_intent = create_new_intent_version(existing_intent, intent_data)

    store[tenant_id][resource_id] = versioned_intent

    INTENT_FILE.write_text(json.dumps(store, indent=2))


def load_intent(tenant_id: str, resource_id: str) -> Optional[Dict[str, Any]]:
    if not INTENT_FILE.exists():
        return None

    store = json.loads(INTENT_FILE.read_text())
    resource_data = store.get(tenant_id, {}).get(resource_id)

    if not resource_data:
        return None

    current_version = resource_data.get("current_version")
    return resource_data["versions"][str(current_version)]["intent"]
