import asyncio

from .base import AIProvider


class GeminiService(AIProvider):
    async def generate_text(self, prompt: str) -> str:
        await asyncio.sleep(1)
        return prompt.upper()

