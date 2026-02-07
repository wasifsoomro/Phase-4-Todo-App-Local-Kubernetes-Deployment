# Todo Chatbot - Kubernetes Deployment

This repository contains a full-stack Todo Chatbot application deployed on Kubernetes using Helm charts. The application consists of a Next.js frontend and FastAPI backend with AI-powered chat capabilities.

## Features

- **Full-stack application**: Next.js frontend with FastAPI backend
- **AI integration**: Cohere-powered chatbot for task management
- **Authentication**: JWT-based authentication with user isolation
- **Database**: Neon PostgreSQL for data persistence
- **Containerized**: Docker images for both frontend and backend
- **Orchestrated**: Kubernetes deployment with Helm charts
- **Secure**: Best practices for container security and secret management

## Architecture

```
┌─────────────────┐    ┌──────────────────┐
│   Frontend      │◄──►│    Backend       │
│  (Next.js)      │    │  (FastAPI)       │
├─────────────────┤    ├──────────────────┤
│  • React UI     │    │  • REST API     │
│  • Chat client  │    │  • AI integration│
│  • Auth client  │    │  • JWT auth     │
└─────────────────┘    └──────────────────┘
         │                       │
         └───────────────────────┘
                    │
        ┌─────────────────────────┐
        │     Neon PostgreSQL     │
        │    (User data)          │
        └─────────────────────────┘
```

## Quick Start

### Prerequisites

- Docker Desktop with Docker Compose
- Minikube or Kind + kubectl + Helm 3+ (for Kubernetes deployment)

### Recommended: Docker Compose Deployment

For local development and testing, we recommend using Docker Compose as it properly handles all environment variables and service dependencies:

1. Ensure Docker is running
2. Start the application:
   ```bash
   docker-compose up -d
   ```

3. Access the application:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - Backend API Docs: http://localhost:8000/docs

4. Verify services are running:
   ```bash
   docker-compose ps
   ```

5. View application logs:
   ```bash
   docker-compose logs frontend
   docker-compose logs backend
   ```

6. Stop the application:
   ```bash
   docker-compose down
   ```

### Alternative: Kubernetes Deployment

When network connectivity issues are resolved, you can deploy to Kubernetes using either Minikube or Kind:

#### Option 1: Using Minikube
1. Start Minikube:
   ```bash
   minikube start --cpus=4 --memory=8192 --disk-size=20g
   minikube addons enable ingress
   ```

2. Configure Docker for Minikube:
   ```bash
   eval $(minikube docker-env)
   ```

3. Load Docker images into Minikube:
   ```bash
   minikube image load todo-frontend:latest
   minikube image load todo-backend:latest
   ```

4. Create secrets:
   ```bash
   # Create namespace
   kubectl create namespace todo-app

   # Create secrets for database, JWT, and auth
   kubectl create secret generic todo-app-db-secret \
     --from-literal=database-url=<your-database-url> \
     --namespace todo-app

   kubectl create secret generic todo-app-jwt-secret \
     --from-literal=jwt-secret=<your-jwt-secret> \
     --namespace todo-app

   kubectl create secret generic todo-app-auth-secret \
     --from-literal=nextauth-secret=<your-nextauth-secret> \
     --namespace todo-app
   ```

5. Install Helm chart:
   ```bash
   helm install todo-app-release charts/todo-app --namespace todo-app --create-namespace
   ```

6. Access the application:
   ```bash
   minikube service todo-app-release-frontend --namespace todo-app
   ```

#### Option 2: Using Kind (Kubernetes in Docker)
1. Create Kind cluster:
   ```bash
   kind create cluster
   ```

2. Load Docker images into Kind:
   ```bash
   kind load docker-image todo-frontend:latest
   kind load docker-image todo-backend:latest
   ```

3. Follow steps 4-6 from the Minikube instructions above.

For complete Kubernetes deployment procedures, refer to `KUBERNETES_DEPLOYMENT_PROCEDURES.md`.

### Important Notes for Direct Container Usage

⚠️ **Warning**: If you run the containers directly through Docker Desktop GUI without using Docker Compose, you must manually specify all required environment variables:

For the backend container, add these environment variables:
- `COHERE_API_KEY=dummy-cohere-key-for-local-testing`
- `DATABASE_URL=postgresql://username:password@host.docker.internal:5432/dbname`
- `JWT_SECRET=supersecret_jwt_key`
- `BETTER_AUTH_SECRET=supersecret_backend_auth_key`
- `FRONTEND_URL=http://localhost:3000`
- `BACKEND_CORS_ORIGINS=http://localhost:3000,http://localhost:8000`
- `BETTER_AUTH_URL=http://localhost:8000`

**Recommendation**: Always use Docker Compose for local development and testing as it properly manages all dependencies and environment variables.

### Deployment

1. Start Minikube:
   ```bash
   minikube start --cpus=4 --memory=8192 --disk-size=20g
   minikube addons enable ingress
   ```

2. Configure Docker for Minikube:
   ```bash
   eval $(minikube docker-env)
   ```

3. Build Docker images:
   ```bash
   docker build -f docker/frontend/Dockerfile -t todo-frontend:latest .
   docker build -f docker/backend/Dockerfile -t todo-backend:latest .
   ```

4. Create secrets:
   ```bash
   # Create secrets for database, JWT, and auth
   kubectl create secret generic todo-app-db-secret \
     --from-literal=database-url=<your-database-url> \
     --namespace todo-app --dry-run=client -o yaml | kubectl apply -f -

   kubectl create secret generic todo-app-jwt-secret \
     --from-literal=jwt-secret=<your-jwt-secret> \
     --namespace todo-app --dry-run=client -o yaml | kubectl apply -f -

   kubectl create secret generic todo-app-auth-secret \
     --from-literal=nextauth-secret=<your-nextauth-secret> \
     --namespace todo-app --dry-run=client -o yaml | kubectl apply -f -
   ```

5. Install Helm chart:
   ```bash
   helm install todo-app-release charts/todo-app --namespace todo-app --create-namespace
   ```

6. Access the application:
   ```bash
   minikube service todo-app-release-frontend --namespace todo-app
   ```

## Configuration

The Helm chart can be customized using values in `charts/todo-app/values.yaml`. Key parameters include:

- `frontend.replicaCount`: Number of frontend pods
- `backend.replicaCount`: Number of backend pods
- `frontend.resources`: Resource limits for frontend
- `backend.resources`: Resource limits for backend
- `secrets`: Configuration for sensitive data

## Project Structure

```
├── docker/                 # Dockerfiles for containerization
│   ├── frontend/           # Next.js frontend Dockerfile
│   └── backend/            # FastAPI backend Dockerfile
├── charts/                 # Helm charts
│   └── todo-app/           # Main application chart
│       ├── Chart.yaml      # Chart metadata
│       ├── values.yaml     # Default values
│       └── templates/      # Kubernetes templates
├── docs/                   # Documentation
│   ├── deployment-guide.md # Deployment instructions
│   └── troubleshooting-guide.md # Troubleshooting
├── specs/                  # Specification files
└── frontend/ & backend/    # Original application code
```

## Security

- Non-root user execution in containers
- Secrets management for sensitive configuration
- Proper resource limits to prevent resource exhaustion
- Network separation between services

## Scaling

The application supports horizontal scaling through:

- Replica sets for both frontend and backend
- Configurable resource limits
- Proper health checks for container orchestration

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Update tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.