#!/bin/bash

# Troubleshooting script for Todo Chatbot deployment
# This script helps diagnose common issues with the deployment

echo "Troubleshooting Todo Chatbot deployment..."

# Check Minikube status
echo "=== Minikube Status ==="
minikube status || echo "Minikube is not running"

# Check Docker images
echo "=== Docker Images ==="
docker images | grep todo- || echo "No todo images found"

# Check Kubernetes resources
echo "=== Kubernetes Resources ==="
kubectl get all

# Check for any failed pods
echo "=== Checking for Failed Pods ==="
kubectl get pods --field-selector=status.phase!=Running,status.phase!=Succeeded -o wide

# Check logs for the frontend deployment if it exists
FRONTEND_POD=$(kubectl get pods -l app=todo-frontend -o jsonpath='{.items[0].metadata.name}' 2>/dev/null)
if [ ! -z "$FRONTEND_POD" ]; then
    echo "=== Frontend Pod Logs ==="
    kubectl logs $FRONTEND_POD
fi

# Check logs for the backend deployment if it exists
BACKEND_POD=$(kubectl get pods -l app=todo-backend -o jsonpath='{.items[0].metadata.name}' 2>/dev/null)
if [ ! -z "$BACKEND_POD" ]; then
    echo "=== Backend Pod Logs ==="
    kubectl logs $BACKEND_POD
fi

# Check events for any issues
echo "=== Recent Events ==="
kubectl get events --sort-by='.lastTimestamp'

# Check if Helm release is deployed
echo "=== Helm Releases ==="
helm list

# Check if there are any resource limit issues
echo "=== Resource Quotas ==="
kubectl get resourcequota
kubectl top nodes 2>/dev/null || echo "Metrics server may not be available"

echo "Troubleshooting completed!"