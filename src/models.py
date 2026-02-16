from datetime import datetime

from sqlalchemy import DateTime, Integer, String, select
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base, SessionLocal


class Message(Base):
    __tablename__ = "messages"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    role: Mapped[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


def list_messages() -> list[Message]:
    with SessionLocal() as session:
        return session.scalars(select(Message).order_by(Message.id.asc())).all()


def create_message(role: str, text: str) -> Message:
    with SessionLocal() as session:
        message = Message(role=role, text=text)
        session.add(message)
        session.commit()
        session.refresh(message)
        return message
