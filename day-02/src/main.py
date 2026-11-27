
import asyncio

from fastapi import FastAPI
from pydantic import BaseModel, Field


app = FastAPI(
    title="Day 2 - AI Engineering Chat API",
    description="A basic asynchronous chat API built with FastAPI and Pydantic.",
    version="1.0.0",
)


# Request model
class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    user_id: str | None = None


# Response model
class ChatResponse(BaseModel):
    reply: str
    user_id: str | None = None
    message_length: int


# Simulated asynchronous response generator
async def generate_reply(message: str) -> str:
    # Simulates waiting for an external service.
    # Later, we can replace this with an actual LLM API call.
    await asyncio.sleep(0.1)

    return f"I received your message: {message}"


# Chat endpoint
@app.post("/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest) -> ChatResponse:

    reply = await generate_reply(payload.message)

    return ChatResponse(
        reply=reply,
        user_id=payload.user_id,
        message_length=len(payload.message),
    )
