# Todo Chatbot Application - Complete Guide

## Overview
This is an AI-powered conversational Todo management system that allows users to manage their tasks through natural language commands. The application consists of a backend API with authentication and a React frontend.

## Features
- Natural language processing for todo management
- User authentication and registration
- Add, list, update, complete, and delete tasks
- Conversation continuity with history
- User-specific data isolation
- MCP tools integration

## Running the Application

### Prerequisites
- Python 3.8+
- Node.js and npm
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

4. Set up environment variables by copying `.env.example` to `.env` and updating the values:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   DATABASE_URL=postgresql://username:password@localhost/dbname
   SECRET_KEY=your_secret_key
   ```

5. Run the application:
   ```bash
   uvicorn main:app --reload
   ```

The backend API will be available at `http://localhost:8000`

### Frontend Setup
1. Open a new terminal and navigate to the frontend directory:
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

The frontend will be available at `http://localhost:5173`

## Using the Application

### Authentication
1. Visit `http://localhost:5173` in your browser
2. Click on "Sign up" to create a new account
3. Enter your name, email, and password
4. After successful registration, you'll be redirected to the login page
5. Log in with your credentials to access the todo management features

### Todo Management
Once logged in, you can:
1. Navigate to the "Chat" page to interact with the AI assistant
2. Enter natural language commands such as:
   - "Add a task to buy groceries"
   - "Show me my tasks"
   - "Mark task 1 as complete"
   - "Delete my first task"
   - "Update task 2 to 'buy milk and bread'"

## API Endpoints

### Authentication
- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login a user and get access token

### Todo Management
- `POST /api/{user_id}/chat` - Main conversational endpoint for todo management

### System
- `GET /` - API home page
- `GET /health` - Health check
- `GET /docs` - Interactive API documentation

## Troubleshooting

### Common Issues
1. **Authentication not working**: Make sure the backend server includes the auth routes (check that `app.include_router(auth_router)` is in main.py)
2. **OpenAI API errors**: Ensure your OpenAI API key is properly configured in the environment variables
3. **Database connection errors**: Verify your database URL is correctly set in the environment variables

### Verifying Backend Routes
Check that the authentication endpoints are available by visiting:
- `http://localhost:8000/docs` - Interactive API documentation
- `http://localhost:8000/openapi.json` - API schema

## Security Notes
- The application implements user authentication and data isolation
- All API requests should be made over HTTPS in production
- Store API keys securely and never expose them in client-side code
- The frontend stores authentication tokens in localStorage (consider using httpOnly cookies in production)

## Stopping the Servers
To stop the running servers:
- Backend: Press Ctrl+C in the terminal where it's running, or use `taskkill /F /T /PID <backend_pid>`
- Frontend: Press Ctrl+C in the terminal where it's running, or use `taskkill /F /T /PID <frontend_pid>`