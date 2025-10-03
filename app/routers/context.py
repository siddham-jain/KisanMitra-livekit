from fastapi import APIRouter
from app.services.context_loader import context_loader

router = APIRouter(prefix="/api/context", tags=["context"])


@router.get("")
async def get_context():
    return {
        "files": context_loader.list_files(),
        "text": context_loader.load_text(),
    }


@router.post("/reload")
async def reload_context():
    return {"text": context_loader.load_text(force=True)}
