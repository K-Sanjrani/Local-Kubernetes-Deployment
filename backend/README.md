# Todo Management System

An AI-powered conversational Todo management system with MCP tools integration.

## Features

- Natural language processing for todo management
- MCP tools integration for task operations
- Conversation continuity
- Secure authentication
- Real-time collaboration
- RESTful API with comprehensive documentation

## Tech Stack

- **Backend**: Python, FastAPI
- **Database**: SQLModel with SQLite (PostgreSQL compatible)
- **AI Integration**: OpenAI GPT-4
- **MCP Tools**: Official MCP SDK
- **Frontend**: React with ChatKit UI

## Setup Instructions

### Prerequisites

- Python 3.11+
- pip package manager

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd todo-chatbot/backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. Run the application:
   ```bash
   uvicorn main:app --reload
   ```

### Alternative: Using the startup script

On Windows, you can use the provided startup script:
```bash
start.bat
```

## API Endpoints

- `GET /` - Home page
- `GET /health` - Health check
- `GET /status` - System status
- `GET /docs` - API documentation (Swagger UI)
- `POST /api/{user_id}/chat` - Main conversational interface
- `GET /api/{user_id}/conversations` - List user conversations
- `GET /api/{user_id}/conversation/{conversation_id}` - Get conversation messages

## Configuration

The application can be configured using environment variables in the `.env` file:

- `DATABASE_URL`: Database connection string
- `SECRET_KEY`: Secret key for JWT tokens
- `OPENAI_API_KEY`: OpenAI API key for AI features
- `DEBUG`: Enable/disable debug mode

## Usage

1. Start the server
2. Access the API documentation at `http://localhost:8000/docs`
3. Use the chat endpoint to interact with the AI assistant:
   ```bash
   curl -X POST "http://localhost:8000/api/user123/chat?message=add%20a%20new%20task" -H "Content-Type: application/json"
   ```

## Architecture

- **Stateless Design**: No in-memory session state; conversation continuity achieved by loading messages from DB
- **MCP Tools**: All task operations performed through standardized MCP tools
- **Security**: Authentication enforced via Better Auth with user data isolation
- **Scalability**: Stateless APIs and MCP tools with database persistence

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License.