from app.services.openai_provider import OpenAIService
from app.services.gemini_provider import GeminiService


def get_provider(name: str):
    if name == 'openai':
        return OpenAIService()
    elif name == 'gemini':
        return GeminiService()
    else:
        raise ValueError('Unknown provider!')
