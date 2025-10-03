from fastapi import APIRouter
from app.agents.worker import worker_options

router = APIRouter(prefix="/api/agents", tags=["agents"]) 


@router.get("/worker")
async def get_worker_info():
    # Placeholder: In production, you would run a separate worker process and possibly return dispatcher info
    return {"ok": True, "worker": {"has_entrypoint": worker_options.entrypoint_fnc is not None}}
