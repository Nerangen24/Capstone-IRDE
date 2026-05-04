from abc import ABC, abstractmethod

class BasePolicy(ABC):
    name: str

    @abstractmethod
    def evaluate(self, intent: dict, usage: dict) -> list[dict]:
        pass

    
    
