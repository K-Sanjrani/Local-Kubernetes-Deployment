#!/bin/bash

# Script to build Docker images for the Todo Chatbot application
# This script should be run in the context where Docker daemon is accessible
# For Minikube, run: eval $(minikube docker-env) before executing this script

set -e  # Exit immediately if a command exits with a non-zero status

echo "Building Docker images for Todo Chatbot application..."

# Build the frontend image
echo "Building frontend image..."
docker build -f src/docker/frontend.Dockerfile -t todo-frontend:latest .

if [ $? -eq 0 ]; then
    echo "✓ Frontend image built successfully"
else
    echo "✗ Failed to build frontend image"
    exit 1
fi

# Build the backend image
echo "Building backend image..."
docker build -f src/docker/backend.Dockerfile -t todo-backend:latest .

if [ $? -eq 0 ]; then
    echo "✓ Backend image built successfully"
else
    echo "✗ Failed to build backend image"
    exit 1
fi

echo "All images built successfully!"
echo "Images available:"
docker images | grep todo-