from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List, Dict
from fastapi.responses import StreamingResponse

from app.models.sessions import session_store
from app.services.cerebras_client import cerebras_client
from app.services.agent_router import messages_for


class ChatRequest(BaseModel):
    session_id: str
    user_input: str
    stream: bool = True
    history: Optional[List[Dict]] = None
    location: Optional[str] = None
    language: Optional[str] = "hi"


router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("")
async def chat(payload: ChatRequest):
    session = session_store.get(payload.session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    msgs = messages_for(
        user_input=payload.user_input,
        history=payload.history,
        location=payload.location,
        language=payload.language or "hi",
    )

    if payload.stream:
        async def gen():
            async for line in cerebras_client.chat_stream(msgs):
                yield line + "\n"
        return StreamingResponse(gen(), media_type="text/event-stream")
    else:
        data = await cerebras_client.chat(msgs)
        return data
