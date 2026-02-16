from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict


class MessageOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    role: str
    text: str
    created_at: datetime


class UserMessageIn(BaseModel):
    text: str


class HistoryEvent(BaseModel):
    type: Literal["history"] = "history"
    messages: list[MessageOut]


class MessageEvent(BaseModel):
    type: Literal["message"] = "message"
    user: MessageOut
    server: MessageOut
