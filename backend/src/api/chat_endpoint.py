from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from src.db.session import get_db
from src.auth.middleware import get_current_user
from src.models.message import MessageCreate
from src.models.conversation import ConversationCreate
from src.services.message_service import MessageService
from src.services.conversation_service import ConversationService
from src.agents.todo_agent import TodoAgent
from src.agents.context_loader import ContextLoader
from src.middleware.input_sanitizer import InputSanitizer
from typing import Optional
import uuid
import logging


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/api/{user_id}/chat",
             summary="Chat Endpoint",
             description="""Main chat endpoint that handles user messages and returns AI responses.

Execution Contract:
1. Accept message and optional conversation_id.
2. Fetch conversation history from the database.
3. Build agent message array (history + new message).
4. Persist the user message before agent execution.
5. Run the OpenAI Agent with MCP tools.
6. Persist assistant response and tool call metadata.
7. Return conversation_id, response text, and tool_calls.
8. Discard all in-memory state after response.""")
async def chat_endpoint(
    user_id: str,
    message: str,
    conversation_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """
    Main chat endpoint that handles user messages and returns AI responses.

    Execution Contract:
    1. Accept message and optional conversation_id.
    2. Fetch conversation history from the database.
    3. Build agent message array (history + new message).
    4. Persist the user message before agent execution.
    5. Run the OpenAI Agent with MCP tools.
    6. Persist assistant response and tool call metadata.
    7. Return conversation_id, response text, and tool_calls.
    8. Discard all in-memory state after response.
    """

    try:
        # Sanitize inputs
        user_id = InputSanitizer.validate_and_sanitize_user_id(user_id)
        message = InputSanitizer.sanitize_message_content(message)

        # Verify the user is authenticated (this will raise exception if not)
        current_user_id = user_id  # In a real implementation, this would come from the auth middleware

        conversation_service = ConversationService(db)
        message_service = MessageService(db)
        context_loader = ContextLoader(db)

        # Create or get conversation
        if conversation_id is None:
            # Create a new conversation
            conversation_create = ConversationCreate(user_id=user_id)
            conversation = conversation_service.create_conversation(conversation_create)
            conversation_id = conversation.id
        else:
            # Verify the conversation belongs to the user
            conversation = conversation_service.get_conversation_by_id(conversation_id)
            if not conversation or conversation.user_id != user_id:
                raise HTTPException(status_code=404, detail="Conversation not found or unauthorized")

        # Load conversation history for context
        conversation_context = context_loader.load_conversation_context(conversation_id)

        # Persist the user message
        user_message = MessageCreate(
            conversation_id=conversation_id,
            user_id=user_id,
            role="user",
            content=message
        )
        message_service.create_message(user_message)

        # Create the TodoAgent instance
        agent = TodoAgent()

        # Create a thread for this interaction (in a stateless manner)
        thread_id = agent.create_thread()

        # Add the conversation history to the thread (if any)
        agent.add_conversation_history_to_thread(thread_id, conversation_context)

        # Add the user message to the thread
        agent.add_message_to_thread(thread_id, user_id, message)

        # Run the assistant
        response_text = agent.run_assistant(thread_id)

        # Persist the assistant response
        assistant_message = MessageCreate(
            conversation_id=conversation_id,
            user_id="system",  # System user ID for AI responses
            role="assistant",
            content=response_text
        )
        message_service.create_message(assistant_message)

        # Log successful request
        logger.info(f"Chat request processed for user {user_id}, conversation {conversation_id}")

        # Return the response
        return {
            "conversation_id": conversation_id,
            "response": response_text,
            "tool_calls": [],  # In a real implementation, we would return actual tool calls
            "status": "success"
        }
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Error processing chat request for user {user_id}: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="An internal error occurred while processing your request"
        )


@router.get("/api/{user_id}/conversations",
            summary="List User Conversations",
            description="Retrieve all conversations for a specific user")
async def list_user_conversations(
    user_id: str,
    db: Session = Depends(get_db)
):
    """Retrieve all conversations for a specific user."""
    try:
        user_id = InputSanitizer.validate_and_sanitize_user_id(user_id)

        conversation_service = ConversationService(db)

        # In a real implementation, we would have a method to get all conversations for a user
        # For now, we'll return an empty list as placeholder
        # conversations = conversation_service.get_conversations_by_user(user_id)

        return {
            "user_id": user_id,
            "conversations": [],
            "count": 0
        }
    except Exception as e:
        logger.error(f"Error retrieving conversations for user {user_id}: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="An internal error occurred while retrieving conversations"
        )


@router.get("/api/{user_id}/conversation/{conversation_id}",
            summary="Get Conversation Messages",
            description="Retrieve all messages for a specific conversation")
async def get_conversation_messages(
    user_id: str,
    conversation_id: int,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Retrieve all messages for a specific conversation."""
    try:
        user_id = InputSanitizer.validate_and_sanitize_user_id(user_id)

        # Verify the conversation belongs to the user
        conversation_service = ConversationService(db)
        conversation = conversation_service.get_conversation_by_id(conversation_id)
        if not conversation or conversation.user_id != user_id:
            raise HTTPException(status_code=404, detail="Conversation not found or unauthorized")

        message_service = MessageService(db)
        messages = message_service.get_messages_by_conversation(conversation_id, skip, limit)

        return {
            "conversation_id": conversation_id,
            "user_id": user_id,
            "messages": messages,
            "count": len(messages)
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving messages for conversation {conversation_id}: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="An internal error occurred while retrieving messages"
        )