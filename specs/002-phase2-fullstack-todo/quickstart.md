# Quickstart Guide: Phase II Full-Stack Todo Application

**Feature**: 002-phase2-fullstack-todo
**Date**: 2026-01-14

## Overview

This guide provides instructions to quickly set up and run the Phase II Full-Stack Todo Application locally. The application consists of a Python FastAPI backend with Neon PostgreSQL database and a Next.js frontend.

## Prerequisites

- Python 3.11+
- Node.js 18+ and npm/yarn
- Docker (optional, for local database)
- Git

## Backend Setup

### 1. Clone the repository
```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Set up Python environment
```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure environment variables
Create a `.env` file in the backend directory:
```env
DATABASE_URL=postgresql://username:password@localhost:5432/todo_db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 4. Set up the database
```bash
# Run database migrations
alembic upgrade head
```

### 5. Run the backend server
```bash
# Start the development server
uvicorn src.main:app --reload --port 8000
```

The backend API will be available at `http://localhost:8000`.

## Frontend Setup

### 1. Navigate to frontend directory
```bash
cd frontend
```

### 2. Install dependencies
```bash
npm install
# or
yarn install
```

### 3. Configure environment variables
Create a `.env.local` file in the frontend directory:
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXTAUTH_SECRET=your-nextauth-secret
NEXTAUTH_URL=http://localhost:3000
```

### 4. Run the development server
```bash
npm run dev
# or
yarn dev
```

The frontend will be available at `http://localhost:3000`.

## Database Setup with Neon

### 1. Create a Neon account
- Go to https://neon.tech/
- Sign up for a free account

### 2. Create a project
- Create a new project in the Neon dashboard
- Note the connection string

### 3. Update your DATABASE_URL in the backend `.env` file with the Neon connection string

## Running Tests

### Backend tests
```bash
# From the backend directory
pytest
```

### Frontend tests
```bash
# From the frontend directory
npm test
# or
yarn test
```

## API Documentation

Once the backend is running, API documentation is available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Common Issues

### Database Connection Issues
- Ensure your Neon PostgreSQL connection is active
- Verify the DATABASE_URL in your environment variables

### CORS Issues
- Make sure the backend allows requests from your frontend origin
- Check the CORS settings in the FastAPI configuration

### Authentication Issues
- Ensure Better Auth is properly configured
- Verify that environment variables for authentication are set correctly