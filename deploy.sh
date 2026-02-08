#!/bin/bash

# Deployment script for the Todo Chatbot application to Minikube
# This script will:
# 1. Check if Minikube is running
# 2. Start Minikube if not running
# 3. Set Docker environment to use Minikube's Docker daemon
# 4. Build Docker images for frontend and backend
# 5. Deploy the application using Helm

set -e  # Exit immediately if a command exits with a non-zero status

echo "Starting deployment of Todo Chatbot application to Minikube..."

# Check if Helm is installed, install if not
if ! command -v helm &> /dev/null; then
    echo "Helm is not installed. Running get_helm.sh to install Helm..."
    cd ..
    ./get_helm.sh
    cd backend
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

# First, navigate to the parent directory
cd ..

# Build frontend image (we already built this)
echo "Frontend image already built."

# Build backend image
echo "Building backend Docker image..."
cd backend
docker build -t todo-backend:latest . --no-cache

# Verify images were built
echo "Verifying Docker images..."
docker images | grep todo-

# Navigate to the Helm chart directory and install the chart
echo "Deploying application using Helm..."
cd ../todo-chatbot-chart
helm install todo-chatbot . --values values.yaml

# Wait for deployments to be ready
echo "Waiting for deployments to be ready..."
kubectl wait --for=condition=ready pod -l app.kubernetes.io/name=todo-chatbot-frontend --timeout=300s
kubectl wait --for=condition=ready pod -l app.kubernetes.io/name=todo-chatbot-backend --timeout=300s

# Display service information
echo "Services created:"
kubectl get services

# Show how to access the application
echo "To access the Todo Chatbot application, run:"
echo "minikube service todo-frontend-service"

echo "Deployment completed successfully!"