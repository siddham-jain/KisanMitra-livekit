from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import ORJSONResponse

from app.core.config import settings
from app.core.logging import configure_logging
from app.core.rate_limit import RateLimitMiddleware
from app.routers.context import router as context_router
from app.routers.sessions import router as sessions_router
from app.routers.chat import router as chat_router
from app.routers.voice_ws import router as voice_ws_router
from app.routers.livekit import router as livekit_router


configure_logging(settings.log_level)

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    default_response_class=ORJSONResponse,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins if isinstance(settings.cors_origins, list) else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rate limit (simple per-process limiter)
app.add_middleware(RateLimitMiddleware, rate_per_minute=settings.rate_limit_per_minute)

# Routers
app.include_router(context_router)
app.include_router(sessions_router)
app.include_router(chat_router)
app.include_router(voice_ws_router)
app.include_router(livekit_router)


@app.get("/")
async def root():
    return {"ok": True, "name": settings.app_name}
