from app.ingestion.base import UsageCollector


class JSONUsageCollector(UsageCollector):

    def __init__(self, payload: dict):
        self.payload = payload

    def collect(self) -> dict:
        return self.payload
