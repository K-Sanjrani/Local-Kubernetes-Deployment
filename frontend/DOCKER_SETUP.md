# Todo Chatbot Frontend - Docker Setup

This directory contains the Docker configuration for the Todo Chatbot frontend application.

## Files

- `Dockerfile`: Defines the container image for the frontend application
- `.dockerignore`: Specifies files and directories to exclude from the Docker image

## Building the Docker Image

To build the frontend Docker image:

```bash
# From the frontend directory
docker build -t todo-frontend:latest .
```

## Running the Container

To run the frontend container:

```bash
# Run with default settings
docker run -p 3000:3000 todo-frontend:latest

# Run with environment variables
docker run -p 3000:3000 -e NEXT_PUBLIC_API_URL=http://localhost:8080 todo-frontend:latest
```

## Docker Compose (Optional)

If you want to run the full application stack with Docker Compose, create a `docker-compose.yml` file:

```yaml
version: '3.8'

services:
  backend:
    build: ../backend
    ports:
      - "8080:8080"
    environment:
      - ENVIRONMENT=development
    depends_on:
      - db

  frontend:
    build: .
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://backend:8080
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

1. Uses `node:18-alpine` as the base image for smaller footprint
2. Installs only production dependencies with `npm ci --only=production`
3. Builds the application in the container during the image build process
4. Excludes unnecessary files via `.dockerignore`

## Environment Variables

The application can be configured using environment variables:

- `NEXT_PUBLIC_API_URL`: URL of the backend API (required for frontend to communicate with backend)
- `NODE_ENV`: Set to 'production' for production builds

## Health Checks

The frontend application serves static assets and React/Next.js pages. The default health check is the root endpoint which should return the main application page.