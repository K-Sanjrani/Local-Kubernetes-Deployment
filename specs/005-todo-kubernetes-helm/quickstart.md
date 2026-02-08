# Quickstart Guide: Todo Chatbot on Kubernetes

**Feature**: Todo Chatbot Kubernetes Helm Deployment
**Date**: 2026-02-06
**Author**: AI Assistant

## Overview
This guide provides quick instructions to deploy the Todo Chatbot application to a local Minikube cluster using Helm charts.

## Prerequisites
- Docker installed and running
- Minikube installed
- kubectl installed
- Helm installed
- Gordon (Docker AI Agent) available (or standard Docker CLI as fallback)

## Steps

### 1. Start Minikube
```bash
minikube start --driver=docker
```

### 2. Set Docker environment to Minikube
```bash
eval $(minikube docker-env)
```

### 3. Build Docker images using Gordon
```bash
# For frontend
gordon create-dockerfile ./frontend
gordon build-image --name todo-frontend:latest ./frontend

# For backend
gordon create-dockerfile ./backend
gordon build-image --name todo-backend:latest ./backend
```

### 4. Verify images are built
```bash
docker images | grep todo-
```

### 5. Install Helm chart
```bash
cd helm/todo-chatbot
helm install todo-chatbot .
```

### 6. Verify deployment
```bash
kubectl get pods
kubectl get services
```

### 7. Access the application
```bash
minikube service todo-frontend-service
```

## Troubleshooting

### Minikube not starting
- Ensure Docker is running
- Try with different driver: `minikube start --driver=virtualbox`

### Images not found in Minikube
- Ensure you ran `eval $(minikube docker-env)` before building
- Verify images exist: `minikube ssh docker images`

### Application not accessible
- Check pod status: `kubectl get pods`
- Check service exposure: `kubectl get services`
- View logs: `kubectl logs deployment/todo-frontend`

## Next Steps
- Customize values in `values.yaml` for different configurations
- Scale deployments: `kubectl scale deployment todo-frontend --replicas=2`
- Upgrade application: `helm upgrade todo-chatbot .`