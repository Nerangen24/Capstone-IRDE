from app.ingestion.base import UsageCollector


class AzureMonitorCollector(UsageCollector):
    """
    Placeholder for Azure Monitor / Log Analytics ingestion.
    """

    def collect(self) -> dict:
        raise NotImplementedError("Azure ingestion not enabled yet")
