from typing import List, Optional
from sqlmodel import Session, select
from src.models.conversation import Conversation, ConversationCreate
from src.db.utils import create_conversation as db_create_conversation, get_conversation_by_id as db_get_conversation_by_id


class ConversationService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def create_conversation(self, conversation_create: ConversationCreate) -> Conversation:
        """Create a new conversation."""
        return db_create_conversation(self.db_session, conversation_create)

    def get_conversation_by_id(self, conversation_id: int) -> Optional[Conversation]:
        """Get a conversation by its ID."""
        return db_get_conversation_by_id(self.db_session, conversation_id)

    def get_conversations_by_user(self, user_id: str, skip: int = 0, limit: int = 100) -> List[Conversation]:
        """Get all conversations for a specific user."""
        statement = select(Conversation).where(Conversation.user_id == user_id).offset(skip).limit(limit)
        return self.db_session.exec(statement).all()

    def update_conversation_metadata(self, conversation_id: int, metadata: dict):
        """Update conversation metadata."""
        # In a real implementation, we would update the conversation record with metadata
        # For now, we'll just return a success indicator
        conversation = self.get_conversation_by_id(conversation_id)
        if conversation:
            # Update conversation metadata in the database
            # This would involve updating a metadata field in the conversation table
            pass
        return True