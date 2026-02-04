import openai
from typing import List, Dict, Any
from src.config import settings
import logging


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TodoAgent:
    def __init__(self):
        # Set the OpenAI API key
        if not settings.OPENAI_API_KEY:
            logger.warning("OPENAI_API_KEY not set in settings")

        # Create the assistant
        self.assistant = openai.beta.assistants.create(
            name="Todo Management Assistant",
            instructions="""
            You are a helpful assistant for managing todos.
            You can add, list, update, complete, and delete tasks.
            Always use the appropriate tools based on user requests.
            If required parameters are missing, ask a clarifying question.
            After every tool call, confirm the action in natural language.
            On errors (e.g., task not found), respond politely and suggest next steps.
            Be friendly and conversational in your responses.
            """,
            model="gpt-4-1106-preview",  # or another appropriate model
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "add_task",
                        "description": "Creates a new task based on user's natural language input",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "user_id": {"type": "string", "description": "Unique identifier of the user"},
                                "title": {"type": "string", "description": "Title of the task to be created"},
                                "description": {"type": "string", "description": "Optional description of the task"}
                            },
                            "required": ["user_id", "title"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "list_tasks",
                        "description": "Retrieves a list of tasks for the specified user, optionally filtered by completion status",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "user_id": {"type": "string", "description": "Unique identifier of the user"},
                                "status": {"type": "string", "enum": ["all", "active", "completed"], "description": "Filter tasks by completion status (default: all)"}
                            },
                            "required": ["user_id"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "complete_task",
                        "description": "Marks a specific task as completed",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "user_id": {"type": "string", "description": "Unique identifier of the user"},
                                "task_id": {"type": "integer", "description": "ID of the task to mark as completed"}
                            },
                            "required": ["user_id", "task_id"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "delete_task",
                        "description": "Removes a specific task from the user's list",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "user_id": {"type": "string", "description": "Unique identifier of the user"},
                                "task_id": {"type": "integer", "description": "ID of the task to delete"}
                            },
                            "required": ["user_id", "task_id"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "update_task",
                        "description": "Modifies an existing task's title or description",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "user_id": {"type": "string", "description": "Unique identifier of the user"},
                                "task_id": {"type": "integer", "description": "ID of the task to update"},
                                "title": {"type": "string", "description": "New title for the task (optional)"},
                                "description": {"type": "string", "description": "New description for the task (optional)"}
                            },
                            "required": ["user_id", "task_id"]
                        }
                    }
                }
            ]
        )

    def get_assistant_id(self):
        """Return the assistant ID."""
        return self.assistant.id

    def create_thread(self):
        """Create a new thread for a conversation."""
        thread = openai.beta.threads.create()
        return thread.id

    def add_message_to_thread(self, thread_id: str, user_id: str, message: str):
        """Add a user message to the thread."""
        openai.beta.threads.messages.create(
            thread_id=thread_id,
            role="user",
            content=message,
            metadata={"user_id": user_id}  # Store user ID as metadata
        )

    def run_assistant(self, thread_id: str):
        """Run the assistant on the thread and get the response."""
        try:
            run = openai.beta.threads.runs.create(
                thread_id=thread_id,
                assistant_id=self.assistant.id
            )

            # Wait for the run to complete
            import time
            while run.status in ["queued", "in_progress"]:
                time.sleep(0.5)
                run = openai.beta.threads.runs.retrieve(thread_id=thread_id, run_id=run.id)

            # Get the messages from the thread
            messages = openai.beta.threads.messages.list(thread_id=thread_id)

            # Return the latest assistant message
            for msg in messages.data:
                if msg.role == "assistant":
                    return msg.content[0].text.value  # Return the first text content

            return "I couldn't process your request. Could you please try again?"
        except Exception as e:
            logger.error(f"Error running assistant: {str(e)}")
            return f"I encountered an error: {str(e)}. Please try again."

    def add_conversation_history_to_thread(self, thread_id: str, conversation_history: list):
        """Add conversation history to the thread."""
        for msg in conversation_history:
            # Only add user messages to the thread for context
            if msg['role'] == 'user':
                openai.beta.threads.messages.create(
                    thread_id=thread_id,
                    role="user",
                    content=msg['content'],
                    metadata={"timestamp": msg.get('timestamp')}
                )