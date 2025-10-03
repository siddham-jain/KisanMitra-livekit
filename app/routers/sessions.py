from fastapi import APIRouter, HTTPException
from app.models.sessions import SessionCreate, SessionInfo, session_store

router = APIRouter(prefix="/api/sessions", tags=["sessions"])


@router.post("", response_model=SessionInfo)
async def create_session(payload: SessionCreate):
    return session_store.create(payload)


@router.get("/{session_id}", response_model=SessionInfo)
async def get_session(session_id: str):
    item = session_store.get(session_id)
    if not item:
        raise HTTPException(status_code=404, detail="Session not found")
    return item


@router.delete("/{session_id}")
async def delete_session(session_id: str):
    ok = session_store.delete(session_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Session not found")
    return {"ok": True}
