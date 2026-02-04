# Todo Chatbot Application Summary

## Overview
This is an AI-powered conversational Todo management system built as a full-stack web application. It combines natural language processing with MCP (Model Context Protocol) tools to allow users to manage their tasks through chat conversations.

## Architecture
The application follows a client-server architecture with:
- **Backend**: Python FastAPI server
- **Database**: PostgreSQL with SQLModel ORM
- **Frontend**: Next.js React application
- **AI Integration**: OpenAI Assistant API for natural language processing

## Key Components

### Backend Structure
- `main.py`: Main FastAPI application with health checks and API endpoints
- `src/api/chat_endpoint.py`: Handles conversational interactions
- `src/agents/todo_agent.py`: AI agent that processes natural language commands
- `src/models/`: Data models for tasks, users, conversations, and messages
- `src/services/`: Business logic for managing data

### Data Models
- **Task**: Represents individual todo items with title, description, completion status
- **User**: User authentication and identification
- **Conversation**: Groups related messages between user and AI
- **Message**: Individual chat messages in a conversation

### AI-Powered Features
The application uses OpenAI's Assistant API with custom tools:
- `add_task`: Creates new tasks from natural language
- `list_tasks`: Retrieves user's tasks with optional filtering
- `complete_task`: Marks tasks as completed
- `delete_task`: Removes tasks from the list
- `update_task`: Modifies existing tasks

### API Endpoints
- `POST /api/{user_id}/chat`: Main conversational endpoint
- `GET /api/{user_id}/conversations`: Lists user's conversations
- `GET /api/{user_id}/conversation/{conversation_id}`: Gets messages in a conversation
- `GET /health`: Health check endpoint
- `GET /status`: System status information

## How It Works
1. User sends a natural language message to the `/api/{user_id}/chat` endpoint
2. The system creates or retrieves a conversation thread
3. The message is processed by the OpenAI Assistant with custom tools
4. The AI determines the appropriate action (add, list, update, complete, delete tasks)
5. The system executes the corresponding function
6. The AI generates a natural language response
7. Both the user message and AI response are stored in the database

## Natural Language Capabilities
The system can understand and respond to various task management commands expressed in natural language, such as:
- "Add a task to buy groceries"
- "Show me my tasks"
- "Mark task 1 as complete"
- "Delete my third task"
- "Update task 2 to 'buy milk and bread'"

## Security & Authentication
- User-specific data isolation
- Input sanitization
- Secure API endpoints
- Conversation privacy (users can only access their own conversations)

## Setup Instructions
Refer to the README.md file for detailed setup instructions for both backend and frontend components.