# Todo Chatbot Kubernetes Deployment Guide

This guide explains how to deploy the Todo Chatbot application to a local Kubernetes cluster using Minikube and Helm.

## Prerequisites

- Docker Desktop (with at least 8GB allocated memory)
- Minikube
- kubectl
- Helm 3+
- Git

## Installation Steps

### 1. Clone the Repository

```bash
git clone <repository-url>
cd hackathon-todo
```

### 2. Start Minikube

```bash
minikube start --cpus=4 --memory=8192 --disk-size=20g
minikube addons enable ingress
```

### 3. Configure Docker for Minikube

```bash
eval $(minikube docker-env)
```

### 4. Build Docker Images

```bash
# Build frontend image
docker build -f docker/frontend/Dockerfile -t todo-frontend:latest .

# Build backend image
docker build -f docker/backend/Dockerfile -t todo-backend:latest .
```

### 5. Create Secrets

Create a file called `secrets.yaml` with your actual secrets:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: todo-app-auth-secret
type: Opaque
data:
  nextauth-secret: <base64-encoded-secret>
---
apiVersion: v1
kind: Secret
metadata:
  name: todo-app-jwt-secret
type: Opaque
data:
  jwt-secret: <base64-encoded-secret>
---
apiVersion: v1
kind: Secret
metadata:
  name: todo-app-db-secret
type: Opaque
data:
  database-url: <base64-encoded-database-url>
```

Apply the secrets:

```bash
kubectl apply -f secrets.yaml
```

### 6. Install Helm Chart

```bash
helm install todo-app-release charts/todo-app --namespace todo-app --create-namespace
```

### 7. Verify Installation

```bash
kubectl get pods -n todo-app
kubectl get services -n todo-app
kubectl get ingress -n todo-app
```

### 8. Access the Application

Get the Minikube IP and access the application:

```bash
minikube ip
```

Access the application at `http://<minikube-ip>` or configure your hosts file to point `todo.local` to the Minikube IP.

## Configuration Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `frontend.image.repository` | Frontend image repository | `localhost:5000/todo-frontend` |
| `frontend.image.tag` | Frontend image tag | `latest` |
| `frontend.replicaCount` | Number of frontend replicas | `1` |
| `backend.image.repository` | Backend image repository | `localhost:5000/todo-backend` |
| `backend.image.tag` | Backend image tag | `latest` |
| `backend.replicaCount` | Number of backend replicas | `1` |

## Troubleshooting

### Common Issues

#### Issue: Minikube fails to start with insufficient memory
**Solution**: Reduce memory allocation or close other applications:
```bash
minikube start --cpus=2 --memory=6144 --disk-size=20g
```

#### Issue: Docker build fails
**Solution**: Ensure Docker is running and you have sufficient disk space

#### Issue: Application fails to connect to database
**Solution**: Verify that the database URL secret is correctly encoded in base64

#### Issue: Ingress not accessible
**Solution**:
1. Verify ingress addon is enabled: `minikube addons enable ingress`
2. Check ingress status: `kubectl get ingress -n todo-app`

#### Issue: Pod stuck in Pending state
**Solution**: Check resource requests exceed available cluster capacity

### Useful Commands

```bash
# Check pod logs
kubectl logs -f deployment/todo-app-frontend -n todo-app
kubectl logs -f deployment/todo-app-backend -n todo-app

# Port forward for testing
kubectl port-forward svc/todo-app-frontend -n todo-app 3000:3000

# Check service endpoints
kubectl get endpoints -n todo-app

# Debug a pod
kubectl run debug --image=curlimages/curl -it --rm --restart=Never -- sh
```

## Uninstall

```bash
helm uninstall todo-app-release -n todo-app
kubectl delete namespace todo-app
```