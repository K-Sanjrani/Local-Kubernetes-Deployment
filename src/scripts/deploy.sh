#!/bin/bash
# Deployment script for the Todo Chatbot application to Minikube using Helm

# Exit immediately if a command exits with a non-zero status
set -e

echo "Starting deployment of Todo Chatbot application to Minikube..."

# Ensure Minikube is running
echo "Checking if Minikube is running..."
minikube status --profile=minikube
if [ $? -ne 0 ]; then
    echo "Minikube is not running. Starting Minikube with Docker driver..."
    minikube start --driver=docker --profile=minikube
fi

# Set Docker environment to use Minikube's Docker daemon
echo "Setting Docker environment to Minikube..."
eval $(minikube -p minikube docker-env)

# Build Docker images
echo "Building Docker images for frontend and backend..."
cd ../frontend
docker build -f ../src/docker/frontend.Dockerfile -t todo-frontend:latest .
cd ../backend
docker build -f ../src/docker/backend.Dockerfile -t todo-backend:latest .

# Verify images were built
echo "Verifying Docker images..."
docker images | grep todo-

# Navigate to Helm chart directory
cd ../src/helm/todo-chatbot

# Install or upgrade the Helm release
echo "Installing/upgrading Helm release..."
helm upgrade --install todo-chatbot . --values values.yaml

# Wait for deployments to be ready
echo "Waiting for deployments to be ready..."
kubectl wait --for=condition=ready pod -l app=todo-frontend --timeout=300s
kubectl wait --for=condition=ready pod -l app=todo-backend --timeout=300s

# Display service information
echo "Services created:"
kubectl get services

# Show how to access the application
echo "To access the Todo Chatbot application, run:"
echo "minikube service todo-frontend-service --url"

echo "Deployment completed successfully!"