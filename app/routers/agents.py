from fastapi import APIRouter, HTTPException, status


router = APIRouter(prefix="/api/agent", tags=["agent"])


@router.post("/switch")
async def switch_agent():
    # Endpoint removed: single farmer advisory agent is now the only persona.
    raise HTTPException(
        status_code=status.HTTP_410_GONE,
        detail="Agent switching is no longer supported. Use the farmer advisor agent.",
    )
