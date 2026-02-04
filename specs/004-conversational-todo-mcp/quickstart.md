# Quickstart Guide: Conversational Todo Management

## Overview
This guide provides instructions to quickly set up and run the AI-powered conversational Todo management system with MCP tools integration.

## Prerequisites
- Python 3.11+
- Node.js 18+ (for frontend)
- PostgreSQL-compatible database (Neon recommended)
- OpenAI API key
- MCP SDK

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables by creating a `.env` file:
   ```
   OPENAI_API_KEY=your_openai_api_key
   DATABASE_URL=postgresql://username:password@host:port/database_name
   SECRET_KEY=your_secret_key_for_auth
   ```

5. Run database migrations:
   ```bash
   alembic upgrade head
   ```

6. Start the backend server:
   ```bash
   uvicorn main:app --reload
   ```

### 3. MCP Server Setup
1. The MCP server runs as part of the backend application
2. Ensure the MCP tools are registered when starting the server
3. Verify MCP endpoints are accessible at `/mcp/` path

### 4. Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables in `.env`:
   ```
   VITE_API_BASE_URL=http://localhost:8000
   ```

4. Start the development server:
   ```bash
   npm run dev
   ```

## Key Components

### Backend Structure
```
backend/
├── src/
│   ├── models/          # SQLModel database models (Task, Conversation, Message)
│   ├── services/        # Business logic services
│   ├── api/             # FastAPI endpoints
│   ├── mcp_server/      # MCP server implementation
│   ├── agents/          # AI agent implementation
│   └── auth/            # Better Auth integration
└── tests/
```

### Frontend Structure
```
frontend/
├── src/
│   ├── components/      # React components including ChatKit UI
│   ├── pages/           # Application pages
│   └── services/        # API service clients
└── tests/
```

## API Endpoints

### Chat Endpoint
- `POST /api/{user_id}/chat` - Main endpoint for conversational interactions
- Accepts user messages and returns AI responses with tool calls

### MCP Endpoints
- `GET /mcp/tools` - Lists available MCP tools
- Various POST endpoints for each MCP tool (add_task, list_tasks, etc.)

## MCP Tools Available

1. **add_task** - Create new tasks
2. **list_tasks** - Retrieve user's tasks
3. **complete_task** - Mark tasks as completed
4. **delete_task** - Remove tasks
5. **update_task** - Modify existing tasks

## Development Workflow

1. Make changes to the code
2. Run tests:
   ```bash
   pytest  # Backend tests
   npm test  # Frontend tests
   ```
3. Commit changes following conventional commits
4. Push to the feature branch

## Troubleshooting

### Common Issues
- **Database connection errors**: Verify DATABASE_URL in .env
- **OpenAI API errors**: Check OPENAI_API_KEY in .env
- **Authentication issues**: Ensure Better Auth is properly configured

### Useful Commands
- Run backend tests: `pytest`
- Format backend code: `black .`
- Lint backend code: `flake8 .`
- Run frontend tests: `npm test`
- Format frontend code: `npm run format`
- Lint frontend code: `npm run lint`

## Next Steps
1. Explore the API documentation at `/docs` when running the backend
2. Review the MCP tool contracts in `/contracts/mcp-tools.md`
3. Check out the data models in `/data-model.md`
4. Look at the detailed implementation plan in `/plan.md`