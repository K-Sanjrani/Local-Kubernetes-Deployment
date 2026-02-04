# Phase II Full-Stack Todo Application

This is the Phase II implementation of the Todo application, featuring a complete full-stack web application with user authentication and todo management capabilities.

## Features

- User registration and authentication
- Todo management (create, read, update, delete)
- Mark todos as complete/incomplete
- User-specific data isolation
- Responsive web interface

## Tech Stack

- **Backend**: Python with FastAPI
- **Database**: PostgreSQL with SQLModel ORM
- **Frontend**: Next.js with React
- **Authentication**: JWT-based authentication

## Setup Instructions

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

4. Set up environment variables by copying `.env.example` to `.env` and updating the values

5. Run the application:
   ```bash
   uvicorn src.main:app --reload
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   # or
   yarn install
   ```

3. Set up environment variables by creating a `.env.local` file with:
   ```
   NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
   ```

4. Run the development server:
   ```bash
   npm run dev
   # or
   yarn dev
   ```

## API Endpoints

- `POST /auth/register` - Register a new user
- `POST /auth/login` - Authenticate a user
- `GET /api/todos` - Get all todos for the authenticated user
- `POST /api/todos` - Create a new todo
- `GET /api/todos/{id}` - Get a specific todo
- `PUT /api/todos/{id}` - Update a specific todo
- `DELETE /api/todos/{id}` - Delete a specific todo
- `PATCH /api/todos/{id}/toggle-complete` - Toggle completion status

## Project Structure

```
backend/
├── src/
│   ├── models/      # Data models
│   ├── services/    # Business logic
│   ├── api/         # API routes
│   ├── auth/        # Authentication logic
│   └── utils/       # Utilities
└── requirements.txt

frontend/
├── src/
│   ├── components/  # Reusable components
│   ├── pages/       # Page components
│   ├── services/    # API service functions
│   ├── hooks/       # Custom hooks
│   └── context/     # React context providers
└── package.json
```

## Environment Variables

### Backend (.env)
- `DATABASE_URL` - Database connection string
- `SECRET_KEY` - Secret key for JWT signing
- `ALGORITHM` - Algorithm for JWT encoding
- `ACCESS_TOKEN_EXPIRE_MINUTES` - Token expiration time

### Frontend (.env.local)
- `NEXT_PUBLIC_API_BASE_URL` - Backend API base URL