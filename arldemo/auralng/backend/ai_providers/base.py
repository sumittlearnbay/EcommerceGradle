from abc import ABC, abstractmethod

class AIProvider(ABC):
    @abstractmethod
    async def get_response(self, question: str) -> str:
        pass
