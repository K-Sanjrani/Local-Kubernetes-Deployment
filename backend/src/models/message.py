from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
from enum import Enum


class MessageRole(str, Enum):
    user = "user"
    assistant = "assistant"


class MessageBase(SQLModel):
    conversation_id: int = Field(foreign_key="conversation.id")
    user_id: str
    role: MessageRole
    content: str = Field(min_length=1)


class Message(MessageBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class MessageCreate(MessageBase):
    pass


class MessageRead(MessageBase):
    id: int
    created_at: datetime


class MessageUpdate(SQLModel):
    content: Optional[str] = Field(default=None, min_length=1)