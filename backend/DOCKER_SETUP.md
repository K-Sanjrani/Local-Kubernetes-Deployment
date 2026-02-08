# Todo Chatbot Backend - Docker Setup

This directory contains the Docker configuration for the Todo Chatbot backend application.

## Files

- `Dockerfile`: Defines the container image for the backend application
- `.dockerignore`: Specifies files and directories to exclude from the Docker image

## Building the Docker Image

To build the backend Docker image:

```bash
# From the backend directory
docker build -t todo-backend:latest .
```

## Running the Container

To run the backend container:

```bash
# Run with default settings
docker run -p 8000:8000 todo-backend:latest

# Run with environment variables
docker run -p 8000:8000 -e ENVIRONMENT=production todo-backend:latest
```

## Docker Compose (Optional)

If you want to run the full application stack with Docker Compose, create a `docker-compose.yml` file:

```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - ENVIRONMENT=development
    volumes:
      - ./backend:/app
    depends_on:
      - db

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    environment:
      - REACT_APP_API_URL=http://localhost:8000
    depends_on:
      - backend

  db:
    image: postgres:15
    environment:
      POSTGRES_DB: todo_db
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

Then run with:

```bash
docker-compose up --build
```

## Image Size Optimization Tips

The Dockerfile uses a multi-stage approach to keep the image size minimal:

1. Uses `python:3.11-slim` as the base image
2. Installs only necessary system dependencies
3. Uses `--no-cache-dir` for pip installations
4. Excludes unnecessary files via `.dockerignore`

## Environment Variables

The application can be configured using environment variables:

- `ENVIRONMENT`: Set to 'production' for production settings
- Database connection variables if needed
- Any other configuration variables defined in the application

## Health Checks

The application includes a health check endpoint at `/health` which returns:
```json
{
  "status": "healthy",
  "version": "1.0.0"
}
```