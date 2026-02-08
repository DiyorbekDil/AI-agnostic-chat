from abc import ABC, abstractmethod


class AIProvider(ABC):
    @abstractmethod
    async def generate_text(self, prompt: str) -> str:
        """Interface for all LLM providers"""
        pass
