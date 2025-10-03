from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from app.core.config import settings

try:
    from livekit import api as lk_api
except Exception as e:
    lk_api = None


class LiveKitTokenRequest(BaseModel):
    room: str
    identity: str
    name: Optional[str] = None


router = APIRouter(prefix="/api/livekit", tags=["livekit"])


@router.post("/token")
async def create_token(payload: LiveKitTokenRequest):
    if lk_api is None:
        raise HTTPException(status_code=500, detail="LiveKit SDK not available")
    if not settings.livekit_api_key or not settings.livekit_api_secret:
        raise HTTPException(status_code=500, detail="LiveKit API credentials not configured")

    # Pass API credentials explicitly from settings to avoid relying on OS env
    token = (
        lk_api.AccessToken(
            api_key=settings.livekit_api_key,
            api_secret=settings.livekit_api_secret,
        )
        .with_identity(payload.identity)
        .with_name(payload.name or payload.identity)
        .with_grants(
            lk_api.VideoGrants(
                room_join=True,
                room=payload.room,
            )
        )
        .to_jwt()
    )
    return {"token": token}
