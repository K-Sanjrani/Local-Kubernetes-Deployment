from typing import List
from sqlmodel import Session
from src.models.message import Message, MessageCreate
from src.db.utils import create_message as db_create_message, get_messages_by_conversation as db_get_messages_by_conversation


class MessageService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def create_message(self, message_create: MessageCreate) -> Message:
        """Create a new message."""
        return db_create_message(self.db_session, message_create)

    def get_messages_by_conversation(
        self,
        conversation_id: int,
        skip: int = 0,
        limit: int = 100
    ) -> List[Message]:
        """Get all messages for a specific conversation."""
        return db_get_messages_by_conversation(self.db_session, conversation_id, skip, limit)

    def get_full_conversation_history(self, conversation_id: int) -> List[Message]:
        """Get the complete conversation history for a specific conversation."""
        return db_get_messages_by_conversation(self.db_session, conversation_id, skip=0, limit=10000)