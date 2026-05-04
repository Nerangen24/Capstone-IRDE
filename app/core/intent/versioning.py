from datetime import datetime
from typing import Dict, Any


def create_new_intent_version(existing_intent: Dict[str, Any], new_intent: Dict[str, Any]) -> Dict[str, Any]:
    """
    Creates a versioned intent structure.
    Maintains historical versions.
    """
    timestamp = datetime.utcnow().isoformat()
    if not existing_intent:
        return {
            "current_version": 1,
            "versions": {
                "1": {
                    "intent": new_intent,
                    "created_at": timestamp
                }
            }
        }
    current_version = existing_intent.get("current_version", 1)
    next_version = current_version + 1
    existing_intent["current_version"] = next_version
    existing_intent["versions"][str(next_version)] = {
        "intent": new_intent,
        "created_at": timestamp
    }
    return existing_intent
