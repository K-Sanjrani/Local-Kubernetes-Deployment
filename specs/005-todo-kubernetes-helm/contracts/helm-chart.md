# Helm Chart Contract: Todo Chatbot

**Feature**: Todo Chatbot Kubernetes Helm Deployment
**Date**: 2026-02-06
**Author**: AI Assistant

## Overview
This document specifies the contract for the Todo Chatbot Helm chart, defining the expected parameters, templates, and behaviors.

## Chart Metadata

```yaml
apiVersion: v2
name: todo-chatbot
description: A Helm chart for deploying the Todo Chatbot application
type: application
version: 1.0.0
appVersion: "1.0.0"
```

## Values Schema

### Global Configuration
```yaml
global:
  imageRegistry: string  # Global image registry override
  storageClass: string   # Global storage class for PVCs
```

### Frontend Configuration
```yaml
frontend:
  enabled: boolean       # Whether to deploy frontend
  replicaCount: integer  # Number of frontend replicas (default: 1)
  image:
    repository: string   # Frontend image repository (default: todo-frontend)
    pullPolicy: string   # Image pull policy (default: IfNotPresent)
    tag: string          # Image tag (default: latest)
  service:
    type: string         # Service type (default: ClusterIP)
    port: integer        # Service port (default: 3000)
  ingress:
    enabled: boolean     # Whether to create ingress (default: false)
    className: string    # Ingress class name
    annotations: object  # Ingress annotations
    hosts: array         # Ingress host definitions
    tls: array           # TLS configuration
  resources: object      # Resource limits and requests
  nodeSelector: object   # Node selection constraints
  tolerations: array     # Tolerations for node taints
  affinity: object       # Node affinity settings
```

### Backend Configuration
```yaml
backend:
  enabled: boolean       # Whether to deploy backend
  replicaCount: integer  # Number of backend replicas (default: 1)
  image:
    repository: string   # Backend image repository (default: todo-backend)
    pullPolicy: string   # Image pull policy (default: IfNotPresent)
    tag: string          # Image tag (default: latest)
  service:
    type: string         # Service type (default: ClusterIP)
    port: integer        # Service port (default: 8080)
  resources: object      # Resource limits and requests
  nodeSelector: object   # Node selection constraints
  tolerations: array     # Tolerations for node taints
  affinity: object       # Node affinity settings
```

## Template Contracts

### Frontend Deployment
- **Template Path**: `templates/frontend-deployment.yaml`
- **Purpose**: Creates a Kubernetes Deployment for the frontend application
- **Requirements**:
  - Must use image from `frontend.image.repository` and `frontend.image.tag`
  - Must set replica count from `frontend.replicaCount`
  - Must expose port 3000 (configurable via `frontend.service.port`)
  - Must include readiness and liveness probes
  - Must set appropriate resource limits

### Frontend Service
- **Template Path**: `templates/frontend-service.yaml`
- **Purpose**: Creates a Kubernetes Service for the frontend application
- **Requirements**:
  - Must expose port from `frontend.service.port`
  - Must target pods with the correct labels
  - Must be of type specified in `frontend.service.type`

### Backend Deployment
- **Template Path**: `templates/backend-deployment.yaml`
- **Purpose**: Creates a Kubernetes Deployment for the backend application
- **Requirements**:
  - Must use image from `backend.image.repository` and `backend.image.tag`
  - Must set replica count from `backend.replicaCount`
  - Must expose port 8080 (configurable via `backend.service.port`)
  - Must include readiness and liveness probes
  - Must set appropriate resource limits

### Backend Service
- **Template Path**: `templates/backend-service.yaml`
- **Purpose**: Creates a Kubernetes Service for the backend application
- **Requirements**:
  - Must expose port from `backend.service.port`
  - Must target pods with the correct labels
  - Must be of type specified in `backend.service.type`

## Default Values

```yaml
frontend:
  enabled: true
  replicaCount: 1
  image:
    repository: todo-frontend
    pullPolicy: IfNotPresent
    tag: "latest"
  service:
    type: ClusterIP
    port: 3000
  resources:
    limits:
      cpu: 250m
      memory: 256Mi
    requests:
      cpu: 100m
      memory: 128Mi
  livenessProbe:
    httpGet:
      path: /
      port: 3000
    initialDelaySeconds: 30
    periodSeconds: 10
  readinessProbe:
    httpGet:
      path: /
      port: 3000
    initialDelaySeconds: 5
    periodSeconds: 5

backend:
  enabled: true
  replicaCount: 1
  image:
    repository: todo-backend
    pullPolicy: IfNotPresent
    tag: "latest"
  service:
    type: ClusterIP
    port: 8080
  resources:
    limits:
      cpu: 250m
      memory: 256Mi
    requests:
      cpu: 100m
      memory: 128Mi
  livenessProbe:
    httpGet:
      path: /health
      port: 8080
    initialDelaySeconds: 30
    periodSeconds: 10
  readinessProbe:
    httpGet:
      path: /health
      port: 8080
    initialDelaySeconds: 5
    periodSeconds: 5
```

## Expected Behavior

### Installation
- Creates frontend and backend deployments with specified replica counts
- Creates corresponding services to expose the applications
- Sets up appropriate resource limits and health checks
- Configures networking for internal service communication

### Upgrades
- Performs rolling updates when image tags are changed
- Preserves persistent data (if any) during upgrades
- Maintains service availability during updates

### Uninstallation
- Removes all created resources (deployments, services)
- Does not remove namespace if created outside the chart
- Cleans up any created secrets or configmaps