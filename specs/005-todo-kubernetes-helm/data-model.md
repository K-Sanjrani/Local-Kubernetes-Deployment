# Data Model: Todo Chatbot Kubernetes Helm Deployment

**Feature**: Todo Chatbot Kubernetes Helm Deployment
**Date**: 2026-02-06
**Author**: AI Assistant

## Overview
This document describes the data structures and entities for the Kubernetes deployment of the Todo Chatbot application.

## Key Entities

### 1. Helm Chart
**Definition**: Packaging format for Kubernetes applications that includes templates and values
**Fields**:
- name: String (todo-chatbot)
- version: String (1.0.0)
- appVersion: String (1.0.0)
- description: String (Todo Chatbot application Helm chart)
- dependencies: Array<HelmDependency> (optional)

### 2. Kubernetes Deployment
**Definition**: Controller that manages application pods and ensures desired state
**Fields**:
- name: String (frontend or backend)
- replicas: Integer (1-2)
- image: String (todo-frontend:latest or todo-backend:latest)
- ports: Array<Port>
- env: Array<EnvironmentVariable>
- resources: ResourceRequirements
- healthChecks: HealthCheckConfig

### 3. Kubernetes Service
**Definition**: Abstraction that defines network access to application pods
**Fields**:
- name: String (frontend-service or backend-service)
- type: String (ClusterIP, NodePort, LoadBalancer)
- ports: Array<ServicePort>
- selector: Map<String, String> (pod selector labels)

### 4. Docker Image
**Definition**: Packaged application with all dependencies for containerized deployment
**Fields**:
- name: String (todo-frontend or todo-backend)
- tag: String (latest)
- baseImage: String (node:alpine or similar)
- buildArgs: Map<String, String> (build arguments)
- exposedPorts: Array<Integer> (ports to expose)

## Relationships

```
Helm Chart (1) -----> (*) Kubernetes Deployment
Helm Chart (1) -----> (*) Kubernetes Service
Kubernetes Deployment (1) -----> (*) Pod
Kubernetes Service (1) -----> (*) Pod
Kubernetes Deployment (1) -----> (1) Docker Image
```

## Validation Rules

### From Requirements:
- FR-005: Deployments and Services must be created for both frontend and backend
- FR-006: Appropriate ports must be configured (frontend ~3000, backend ~5000/8080)
- FR-007: Replica counts must be 1-2 per component
- FR-010: Correct image tags must be used (todo-frontend:latest, todo-backend:latest)

### Additional Validations:
- Each service must have a corresponding deployment
- Port configurations must match between deployments and services
- Health checks must be configured appropriately
- Resource limits must be set to prevent excessive consumption

## State Transitions

### Deployment Lifecycle:
1. **Created**: Deployment manifest applied to cluster
2. **Scaling**: Replica count adjusted based on demand
3. **Updating**: New image version deployed with rolling update
4. **Deleting**: Deployment and associated pods removed

### Service Lifecycle:
1. **Created**: Service manifest applied to cluster
2. **Endpoints Updated**: When pods are created/removed
3. **Modified**: Port or selector changes
4. **Deleted**: Service removed from cluster