import asyncio

from .base import AIProvider


class OpenAIService(AIProvider):
    async def generate_text(self, prompt: str) -> str:
        await asyncio.sleep(1)
        return f"OpenAI: {prompt[::-1]}"
