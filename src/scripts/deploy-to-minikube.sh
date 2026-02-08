#!/bin/bash

# Deployment script for the Todo Chatbot application to Minikube
# This script will:
# 1. Install Helm if not present
# 2. Start Minikube if not running
# 3. Set Docker environment to use Minikube's Docker daemon
# 4. Build Docker images for frontend and backend
# 5. Deploy the application using Helm

set -e  # Exit immediately if a command exits with a non-zero status

echo "Starting deployment of Todo Chatbot application to Minikube..."

# Check if Helm is installed, install if not
if ! command -v helm &> /dev/null; then
    echo "Helm is not installed. Running get_helm.sh to install Helm..."
    ./get_helm.sh
else
    echo "Helm is already installed:"
    helm version --short
fi

# Check if Minikube is running
if ! minikube status &> /dev/null; then
    echo "Minikube is not running. Starting Minikube with Docker driver..."
    minikube start --driver=docker
else
    echo "Minikube is already running."
fi

# Set Docker environment to use Minikube's Docker daemon
echo "Setting Docker environment to use Minikube's Docker daemon..."
eval $(minikube docker-env)

# Build Docker images
echo "Building Docker images for frontend and backend..."
cd ..
docker build -f src/docker/frontend.Dockerfile -t todo-frontend:latest .
if [ $? -eq 0 ]; then
    echo "✓ Frontend image built successfully"
else
    echo "✗ Failed to build frontend image"
    exit 1
fi

docker build -f src/docker/backend.Dockerfile -t todo-backend:latest .
if [ $? -eq 0 ]; then
    echo "✓ Backend image built successfully"
else
    echo "✗ Failed to build backend image"
    exit 1
fi

# Verify images were built
echo "Verifying Docker images..."
docker images | grep todo-

# Navigate to the Helm chart directory and install the chart
echo "Deploying application using Helm..."
cd src/helm/todo-chatbot
helm install todo-chatbot . --values values.yaml

# Wait for deployments to be ready
echo "Waiting for deployments to be ready..."
kubectl wait --for=condition=ready pod -l app=todo-frontend --timeout=300s
kubectl wait --for=condition=ready pod -l app=todo-backend --timeout=300s

# Display service information
echo "Services created:"
kubectl get services

# Show how to access the application
echo "To access the Todo Chatbot application, run:"
echo "minikube service todo-frontend-service"

echo "Deployment completed successfully!"