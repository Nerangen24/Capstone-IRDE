def temporal_decay_score(score: int, age_days: int) -> int:
    """
    Older violations reduce in importance.
    """
    decay = max(0.5, 1 - (age_days * 0.05))
    return int(score * decay)
