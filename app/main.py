from fastapi import FastAPI, HTTPException


from app.schemas import ChatRequest, ChatResponse
from app.factory import get_provider


app = FastAPI(
    title="AI Agnostic chat",
    version="0.1.0"
)


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        provider = get_provider(request.provider)
        answer = await provider.generate_text(request.prompt)
        return ChatResponse(
            provider=request.provider,
            response=answer
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))