# Todo Chatbot Kubernetes Deployment

This repository contains the deployment configuration for the Todo Chatbot application on a local Kubernetes cluster using Minikube and Helm.

## Prerequisites

- Docker Desktop running
- Minikube installed and configured
- kubectl installed
- Helm installed
- Node.js and npm (for building frontend if needed)

## Docker Setup

The application includes Docker configurations for both frontend and backend:

### Backend Docker Setup
- Dockerfile: `backend/Dockerfile`
- .dockerignore: `backend/.dockerignore`
- Build command: `docker build -t todo-backend:latest .` (from backend directory)

### Frontend Docker Setup
- Dockerfile: `frontend/Dockerfile`
- .dockerignore: `frontend/.dockerignore`
- Build command: `docker build -t todo-frontend:latest .` (from frontend directory)

## Deployment Scripts

### 1. build-images.sh
Builds the Docker images for the frontend and backend applications.

```bash
# Make the script executable
chmod +x src/scripts/build-images.sh

# Run the script
./src/scripts/build-images.sh
```

### 2. deploy-to-minikube.sh
Deploys the Todo Chatbot application to a local Minikube cluster.

```bash
# Make the script executable
chmod +x src/scripts/deploy-to-minikube.sh

# Run the deployment
./src/scripts/deploy-to-minikube.sh
```

### 3. check-status.sh
Checks the status of the deployed application.

```bash
# Make the script executable
chmod +x src/scripts/check-status.sh

# Run the status check
./src/scripts/check-status.sh
```

### 4. troubleshoot.sh
Diagnoses common issues with the deployment.

```bash
# Make the script executable
chmod +x src/scripts/troubleshoot.sh

# Run troubleshooting
./src/scripts/troubleshoot.sh
```

## Manual Deployment Steps

If you prefer to deploy manually instead of using the scripts:

1. Start Minikube:
   ```bash
   minikube start --driver=docker
   ```

2. Set Docker environment to Minikube:
   ```bash
   eval $(minikube docker-env)
   ```

3. Build Docker images:
   ```bash
   docker build -f src/docker/frontend.Dockerfile -t todo-frontend:latest .
   docker build -f backend/Dockerfile -t todo-backend:latest .
   ```

4. Deploy using Helm:
   ```bash
   cd todo-chatbot-chart
   helm install todo-chatbot . --values values.yaml
   ```

5. Access the application:
   ```bash
   minikube service todo-frontend-service
   ```

## Architecture

The application consists of two main components:

1. **Frontend**: A Next.js application that provides the user interface
2. **Backend**: A FastAPI application that provides the API endpoints

Both components are containerized and deployed as Kubernetes deployments with corresponding services.

## Helm Chart Structure

The Helm chart is located at `todo-chatbot-chart/` and includes:

- `Chart.yaml`: Chart metadata
- `values.yaml`: Default configuration values
- `templates/`: Kubernetes manifest templates
  - `frontend-deployment.yaml`: Frontend deployment definition
  - `frontend-service.yaml`: Frontend service definition
  - `backend-deployment.yaml`: Backend deployment definition
  - `backend-service.yaml`: Backend service definition
  - `_helpers.tpl`: Template helper functions
  - `NOTES.txt`: Post-installation notes

## Troubleshooting

Common issues and solutions:

1. **Minikube won't start**: Ensure Docker Desktop is running and you have sufficient resources allocated to Docker.

2. **Images not found**: Make sure you've run `eval $(minikube docker-env)` before building images.

3. **Application not accessible**: Check if the services are properly exposed and if there are any network policies blocking access.

4. **Pods stuck in 'Pending' state**: Check if there are sufficient resources in the cluster or if there are any node selector constraints preventing scheduling.