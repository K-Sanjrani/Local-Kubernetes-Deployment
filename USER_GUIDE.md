# Todo Chatbot Application - User Guide

## Overview
This is an AI-powered conversational Todo management system that allows users to manage their tasks using natural language commands. The application consists of a backend API that processes natural language input and performs todo management operations.

## Features
- Natural language processing for todo management
- Add, list, update, complete, and delete tasks
- Conversation continuity with history
- User-specific data isolation
- MCP tools integration
- Real-time collaboration capabilities

## How to Run the Application

### Prerequisites
- Python 3.8+
- OpenAI API key (for full functionality)

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables by copying `.env.example` to `.env` and updating the values, especially:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   DATABASE_URL=postgresql://username:password@localhost/dbname
   SECRET_KEY=your_secret_key
   ```

5. Run the application:
   ```bash
   uvicorn main:app --reload
   ```

The API will be available at `http://localhost:8000`

## API Endpoints

### GET /
Returns basic API information and features.

### GET /health
Health check endpoint returning system status.

### GET /docs
Interactive API documentation (Swagger UI).

### POST /api/{user_id}/chat
Main endpoint for conversational todo management.

**Request Body:**
```json
{
  "message": "your natural language command",
  "conversation_id": null  // Optional, for continuing existing conversations
}
```

**Example Requests:**
- `"message": "Add a task to buy groceries"`
- `"message": "List my tasks"`
- `"message": "Mark task 1 as complete"`
- `"message": "Delete my first task"`

## Natural Language Commands
The application supports various natural language commands:

- **Adding tasks:** "Add a task to buy groceries", "Create a task to call mom"
- **Listing tasks:** "Show me my tasks", "What do I have to do?", "List all tasks"
- **Completing tasks:** "Mark task 1 as complete", "Complete the second task"
- **Deleting tasks:** "Delete task 3", "Remove the first task"
- **Updating tasks:** "Change task 2 to 'buy milk and bread'", "Update the description of task 1"

## Frontend Setup (Optional)
To run the complete full-stack application:

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables by creating a `.env.local` file:
   ```
   NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
   ```

4. Run the development server:
   ```bash
   npm run dev
   ```

The frontend will be available at `http://localhost:3000`

## Configuration
The application uses the following environment variables (defined in `.env`):

- `OPENAI_API_KEY`: Your OpenAI API key for AI functionality
- `DATABASE_URL`: Database connection string
- `SECRET_KEY`: Secret key for JWT signing
- `ALGORITHM`: Algorithm for JWT encoding
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time

## Troubleshooting
- If you get 500 errors on the chat endpoint, make sure your OpenAI API key is properly configured
- Check that the database is accessible if you get database connection errors
- Ensure CORS settings are appropriate for your deployment environment

## Security Notes
- The application implements user authentication and data isolation
- All API requests should be made over HTTPS in production
- Store API keys securely and never expose them in client-side code