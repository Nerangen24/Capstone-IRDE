import json
from pathlib import Path
from datetime import datetime

AUDIT_FILE = Path("intents/audit_log.json")


def log_event(event_type: str, data: dict):
    # Ensure file exists
    if not AUDIT_FILE.exists():
        AUDIT_FILE.write_text("[]")

    try:
        logs = json.loads(AUDIT_FILE.read_text())
    except json.JSONDecodeError:
        logs = []

    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "event": event_type,
        "data": data
    }

    logs.append(log_entry)

    # ✅ SAFE WRITE (always valid JSON)
    AUDIT_FILE.write_text(json.dumps(logs, indent=2))