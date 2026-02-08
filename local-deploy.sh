#!/bin/bash

# Local Kubernetes Deployment Script for Todo Chatbot
# This script will:
# 1. Ensure Minikube is running
# 2. Set Docker environment to use Minikube's Docker daemon
# 3. Ensure Docker images are available in Minikube
# 4. Deploy the application using Helm

set -e  # Exit immediately if a command exits with a non-zero status

echo "Starting local deployment of Todo Chatbot application..."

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

# Ensure Docker images are available in Minikube
echo "Ensuring Docker images are available in Minikube..."
docker images | grep todo-frontend || echo "Frontend image not found locally"
docker images | grep todo-backend || echo "Backend image not found locally"

# Build or pull images if needed
if [[ "$(docker images -q todo-frontend:latest 2> /dev/null)" == "" ]]; then
    echo "Building frontend Docker image..."
    cd frontend
    docker build -t todo-frontend:latest . -f Dockerfile.workaround
    cd ..
else
    echo "Frontend image already exists."
fi

if [[ "$(docker images -q todo-backend:latest 2> /dev/null)" == "" ]]; then
    echo "Building backend Docker image..."
    cd backend
    docker build -t todo-backend:latest . -f Dockerfile.fixed
    cd ..
else
    echo "Backend image already exists."
fi

# Verify images were built
echo "Verifying Docker images..."
docker images | grep todo-

# Navigate to the Helm chart directory and install/update the chart
echo "Deploying application using Helm..."
cd todo-chatbot-chart

# Check if release already exists
if helm status todo-chatbot &> /dev/null; then
    echo "Updating existing release..."
    helm upgrade todo-chatbot . --values values.yaml
else
    echo "Installing new release..."
    helm install todo-chatbot . --values values.yaml
fi

# Wait for deployments to be ready
echo "Waiting for deployments to be ready..."
kubectl wait --for=condition=ready pod -l app.kubernetes.io/name=todo-chatbot-frontend --timeout=300s
kubectl wait --for=condition=ready pod -l app.kubernetes.io/name=todo-chatbot-backend --timeout=300s

# Display service information
echo "Services created:"
kubectl get services

# Show how to access the application
echo "To access the Todo Chatbot application, run one of the following commands:"
echo "1. Port forward for local access:"
echo "   kubectl port-forward svc/todo-chatbot-frontend 3000:80"
echo "2. Or use minikube tunnel in a separate terminal:"
echo "   minikube tunnel"
echo "3. Or get the service URL:"
echo "   minikube service todo-chatbot-frontend --url"

echo "Deployment completed successfully!"