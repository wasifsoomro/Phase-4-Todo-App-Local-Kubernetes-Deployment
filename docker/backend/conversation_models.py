from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
import uuid


class ConversationBase(SQLModel):
    user_id: str = Field(index=True)


class Conversation(ConversationBase, table=True):
    """
    Conversation table to store chat conversation metadata
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class MessageBase(SQLModel):
    user_id: str = Field(index=True)
    conversation_id: int = Field(foreign_key="conversation.id")
    role: str = Field(regex="(user|assistant)")  # user or assistant
    content: str


class Message(MessageBase, table=True):
    """
    Messages table to store individual chat messages
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    conversation_id: int = Field(foreign_key="conversation.id")
    role: str = Field(regex="(user|assistant)")  # user or assistant
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)


class ConversationRead(ConversationBase):
    id: int
    created_at: datetime
    updated_at: datetime


class MessageRead(MessageBase):
    id: int
    created_at: datetime


class ConversationCreate(ConversationBase):
    pass


class MessageCreate(MessageBase):
    pass