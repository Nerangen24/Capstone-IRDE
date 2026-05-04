from abc import ABC, abstractmethod


class UsageCollector(ABC):

    @abstractmethod
    def collect(self) -> dict:
        pass
