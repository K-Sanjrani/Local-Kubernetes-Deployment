from typing import List
from sqlmodel import Session
from src.services.message_service import MessageService
from src.models.message import Message


class ContextLoader:
    """Class to handle conversation context hydration."""
    
    def __init__(self, db_session: Session):
        self.db_session = db_session
        self.message_service = MessageService(db_session)
    
    def load_conversation_context(self, conversation_id: int) -> List[dict]:
        """Load conversation history and format it for the AI agent."""
        messages = self.message_service.get_full_conversation_history(conversation_id)
        
        # Convert messages to the format expected by the AI agent
        context_messages = []
        for msg in messages:
            context_messages.append({
                "role": msg.role,
                "content": msg.content,
                "timestamp": msg.created_at.isoformat() if msg.created_at else None
            })
        
        return context_messages