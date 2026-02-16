import json
from pathlib import Path

from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse
from pydantic import ValidationError

from .models import create_message, list_messages
from .schema import HistoryEvent, MessageEvent, MessageOut, UserMessageIn

ACK_TEXT = "Acknolwedged"

router = APIRouter()


@router.get("/")
def read_index() -> FileResponse:
    return FileResponse(Path(__file__).parent / "static" / "index.html")


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.websocket("/ws")
async def chat_socket(websocket: WebSocket) -> None:
    await websocket.accept()

    history = [MessageOut.model_validate(message) for message in list_messages()]
    await websocket.send_json(HistoryEvent(messages=history).model_dump(mode="json"))

    try:
        while True:
            payload = await websocket.receive_text()
            try:
                data = json.loads(payload)
                incoming = UserMessageIn.model_validate(data)
            except (json.JSONDecodeError, ValidationError):
                continue

            text = incoming.text.strip()
            if not text:
                continue

            user = MessageOut.model_validate(create_message("user", text))
            server = MessageOut.model_validate(create_message("server", ACK_TEXT))
            response = MessageEvent(user=user, server=server)
            await websocket.send_json(response.model_dump(mode="json"))
    except WebSocketDisconnect:
        return
