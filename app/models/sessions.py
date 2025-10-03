from pydantic import BaseModel, Field
from typing import Dict, Optional
from uuid import uuid4
from datetime import datetime, timezone

class SessionCreate(BaseModel):
    user_id: Optional[str] = None


class SessionInfo(BaseModel):
    session_id: str
    user_id: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class SessionStore:
    def __init__(self) -> None:
        self._sessions: Dict[str, SessionInfo] = {}

    def create(self, data: SessionCreate) -> SessionInfo:
        sid = uuid4().hex
        item = SessionInfo(session_id=sid, user_id=data.user_id)
        self._sessions[sid] = item
        return item

    def get(self, session_id: str) -> Optional[SessionInfo]:
        return self._sessions.get(session_id)

    def delete(self, session_id: str) -> bool:
        return self._sessions.pop(session_id, None) is not None


session_store = SessionStore()
