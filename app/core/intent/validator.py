from datetime import datetime
from typing import Dict


def evaluate_intent_state(intent: Dict, usage: Dict) -> str:
    """
    Determines whether deviation is:
    - ACCEPTABLE_EVOLUTION
    - UNDECLARED_CHANGE
    - POLICY_VIOLATION
    """

    # If usage exceeds intent but intent was recently updated
    intent_time = datetime.fromisoformat(intent["approved_at"])
    usage_time = datetime.fromisoformat(usage["date"])

    delta_hours = abs((usage_time - intent_time).total_seconds()) / 3600

    if delta_hours < 24:
        return "ACCEPTABLE_EVOLUTION"

    return "UNDECLARED_CHANGE"
