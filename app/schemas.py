from pydantic import BaseModel
from typing import Literal


class ChatRequest(BaseModel):
    provider: Literal["openai", "gemini"]
    prompt: str


class ChatResponse(BaseModel):
    provider: str
    response: str
