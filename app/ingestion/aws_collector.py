from app.ingestion.base import UsageCollector


class CloudWatchCollector(UsageCollector):

    def collect(self) -> dict:
        raise NotImplementedError("AWS ingestion not enabled yet")
