# Quickstart Guide: Conversational Todo Management

## Overview
This guide will help you quickly set up and run the conversational Todo management system with MCP tools integration.

## Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL-compatible database (Neon recommended)
- OpenAI API key
- MCP SDK

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd todo-chatbot
```

### 2. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration (database URL, OpenAI key, etc.)

# Run database migrations
alembic upgrade head
```

### 3. Frontend Setup
```bash
# From the project root
cd frontend

# Install dependencies
npm install

# Set up environment variables
cp .env.example .env.local
# Edit .env.local with your backend API URL
```

### 4. Running the Application
```bash
# Terminal 1: Start the backend
cd backend
uvicorn src.main:app --reload

# Terminal 2: Start the frontend
cd frontend
npm run dev
```

## Using the System

### 1. User Registration/Login
- Visit the frontend application
- Register a new account or sign in with existing credentials

### 2. Interacting with the AI Assistant
- Type natural language commands in the chat interface
- Examples:
  - "Add a task to buy groceries"
  - "Show me my tasks"
  - "Mark the meeting as completed"
  - "Delete the reminder about the call"

### 3. Viewing Tool Calls
- The system will display both the AI response and the underlying MCP tool calls
- This provides transparency into how the system processed your request

## Development
For development, run the backend and frontend in separate terminals with hot-reload enabled:

Backend:
```bash
cd backend
uvicorn src.main:app --reload
```

Frontend:
```bash
cd frontend
npm run dev
```

## Testing
Run backend tests:
```bash
cd backend
pytest
```

Run frontend tests:
```bash
cd frontend
npm test
```

## Architecture Overview
- **Backend**: FastAPI application with OpenAI integration
- **Database**: Neon PostgreSQL with SQLModel ORM
- **Authentication**: Better Auth
- **AI Agent**: OpenAI Agents SDK with MCP tools
- **Frontend**: Next.js application with ChatKit UI