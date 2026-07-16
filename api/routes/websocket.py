from fastapi import APIRouter
from fastapi import WebSocket
from fastapi import WebSocketDisconnect

from api.services.websocket_service import WebSocketService

router = APIRouter()

service = WebSocketService()


@router.websocket("/ws/tracks")
async def websocket_tracks(websocket: WebSocket):

    await websocket.accept()

    try:

        await service.stream(websocket)

    except WebSocketDisconnect:

        print("Client disconnected")