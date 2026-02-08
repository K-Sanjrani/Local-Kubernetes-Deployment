#!/bin/bash

# Script to verify the deployment after installation

echo "Verifying the Todo Chatbot deployment..."

# Check if the pods are running
echo "Checking pods status..."
kubectl get pods

# Check if the services are created
echo "Checking services..."
kubectl get services

# Check if the deployments are ready
echo "Checking deployments..."
kubectl get deployments

# Wait for the frontend and backend pods to be ready
echo "Waiting for pods to be ready..."
kubectl wait --for=condition=ready pod -l app=todo-frontend --timeout=300s
kubectl wait --for=condition=ready pod -l app=todo-backend --timeout=300s

# Test the backend service
echo "Testing backend service..."
kubectl port-forward svc/todo-backend-service 8080:8080 &
PORT_FORWARD_PID=$!
sleep 5
curl -I http://localhost:8080/health
kill $PORT_FORWARD_PID

# Test the frontend service
echo "Testing frontend service..."
kubectl port-forward svc/todo-frontend-service 3000:80 --timeout=10s &
PORT_FORWARD_PID=$!
sleep 5
curl -I http://localhost:3000/
kill $PORT_FORWARD_PID

echo "Verification completed!"