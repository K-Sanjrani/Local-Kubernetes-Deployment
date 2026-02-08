#!/bin/bash

# Script to check the status of the Todo Chatbot deployment
# This script verifies that all components are running correctly

echo "Checking status of Todo Chatbot deployment..."

# Check if we're in the correct context
if ! kubectl cluster-info &> /dev/null; then
    echo "✗ Kubernetes cluster is not accessible"
    echo "Make sure Minikube is running: minikube start --driver=docker"
    exit 1
fi

echo "✓ Kubernetes cluster is accessible"

# Check namespaces
echo "Checking namespaces..."
kubectl get namespaces

# Check deployments
echo "Checking deployments..."
kubectl get deployments

# Check pods
echo "Checking pods..."
kubectl get pods

# Check services
echo "Checking services..."
kubectl get services

# Check if our application pods are running
echo "Checking Todo Chatbot pods specifically..."
kubectl get pods -l app=todo-frontend
kubectl get pods -l app=todo-backend

# Check pod statuses in detail
echo "Checking detailed pod statuses..."
kubectl describe pods -l app=todo-frontend 2>/dev/null || echo "No frontend pods found"
kubectl describe pods -l app=todo-backend 2>/dev/null || echo "No backend pods found"

# Check service endpoints
echo "Checking service endpoints..."
kubectl get endpoints

# Test connectivity between services if they exist
FRONTEND_SVC=$(kubectl get svc -l app=todo-frontend --no-headers -o custom-columns=":metadata.name" 2>/dev/null)
BACKEND_SVC=$(kubectl get svc -l app=todo-backend --no-headers -o custom-columns=":metadata.name" 2>/dev/null)

if [ ! -z "$FRONTEND_SVC" ]; then
    echo "Frontend service: $FRONTEND_SVC"
    kubectl describe service $FRONTEND_SVC
fi

if [ ! -z "$BACKEND_SVC" ]; then
    echo "Backend service: $BACKEND_SVC"
    kubectl describe service $BACKEND_SVC
fi

echo "Status check completed!"