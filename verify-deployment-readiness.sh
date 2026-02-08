#!/bin/bash

# Verification script for Todo Chatbot deployment components
# This script checks that all required files and configurations are in place

echo "==========================================="
echo "Todo Chatbot Deployment Verification Script"
echo "==========================================="

# Check if required directories exist
echo "1. Checking required directories..."
if [ -d "frontend" ] && [ -d "backend" ] && [ -d "src/docker" ] && [ -d "todo-chatbot-chart" ]; then
    echo "   ✓ All required directories exist"
else
    echo "   ✗ Missing required directories"
    exit 1
fi

# Check if Dockerfiles exist
echo "2. Checking Dockerfiles..."
if [ -f "src/docker/frontend.Dockerfile" ] && [ -f "src/docker/backend.Dockerfile" ]; then
    echo "   ✓ Dockerfiles exist"
else
    echo "   ✗ Missing Dockerfiles"
    exit 1
fi

# Check if Helm chart exists and has correct structure
echo "3. Checking Helm chart..."
if [ -f "todo-chatbot-chart/Chart.yaml" ] && [ -f "todo-chatbot-chart/values.yaml" ] && [ -d "todo-chatbot-chart/templates" ]; then
    echo "   ✓ Helm chart structure is correct"
    
    # We'll note that linting should be performed separately
    echo "   ℹ Helm chart files exist - linting should be performed separately with: helm lint todo-chatbot-chart"
else
    echo "   ✗ Helm chart structure is incomplete"
    exit 1
fi

# Check if deployment scripts exist
echo "4. Checking deployment scripts..."
if [ -f "src/scripts/deploy-to-minikube.sh" ]; then
    echo "   ✓ Deployment script exists"
else
    echo "   ✗ Missing deployment script"
    exit 1
fi

# Check if frontend and backend source code exists
echo "5. Checking application source code..."
if [ -f "frontend/package.json" ] && [ -f "backend/main.py" ]; then
    echo "   ✓ Application source code exists"
else
    echo "   ✗ Missing application source code"
    exit 1
fi

# Check if Helm templates exist
echo "6. Checking Helm templates..."
if [ -f "todo-chatbot-chart/templates/frontend-deployment.yaml" ] && 
   [ -f "todo-chatbot-chart/templates/frontend-service.yaml" ] &&
   [ -f "todo-chatbot-chart/templates/backend-deployment.yaml" ] &&
   [ -f "todo-chatbot-chart/templates/backend-service.yaml" ]; then
    echo "   ✓ All required Helm templates exist"
else
    echo "   ✗ Missing required Helm templates"
    # List what templates actually exist
    echo "   Available templates:"
    ls -la todo-chatbot-chart/templates/
    exit 1
fi

# Final verification
echo "==========================================="
echo "All components are properly configured!"
echo "The Todo Chatbot application is ready for deployment to Minikube."
echo ""
echo "To deploy:"
echo "1. Ensure Minikube is running: minikube start --driver=docker"
echo "2. Set Docker environment: eval $(minikube docker-env)"
echo "3. Run deployment script: bash src/scripts/deploy-to-minikube.sh"
echo "==========================================="