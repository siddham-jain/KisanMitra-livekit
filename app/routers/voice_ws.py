from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import Optional

router = APIRouter(prefix="/ws", tags=["voice-ws"])


@router.websocket("/voice")
async def voice_ws(websocket: WebSocket):
    await websocket.accept()
    try:
        # Expecting binary PCM chunks from client; echo back simple acks for now
        while True:
            message = await websocket.receive()
            if "bytes" in message and message["bytes"] is not None:
                # PCM chunk received
                await websocket.send_json({"ack": True, "bytes": len(message["bytes"])})
            elif "text" in message and message["text"] is not None:
                # Control message
                await websocket.send_json({"echo": message["text"]})
    except WebSocketDisconnect:
        return
