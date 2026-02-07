# Todo Chatbot Application - Local Development Guide

This guide explains how to set up and run the Todo Chatbot application locally for development.

## Prerequisites

- Docker Desktop installed
- Docker Compose installed
- At least 4GB RAM available

## Quick Start

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd <repo-directory>
```

### 2. Build the Docker images (if not already built)
```bash
# Build backend image
docker build -t todo-backend:latest -f docker/backend/Dockerfile docker/backend

# Build frontend image
docker build -t todo-frontend:latest -f docker/frontend/Dockerfile docker/frontend
```

### 3. Start the application
```bash
docker-compose -f docker-compose-local.yml up -d
```

### 4. Access the application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **Backend API Docs**: http://localhost:8000/docs

## Development Workflow

### For Colleagues:
1. Pull the latest Docker images from registry (if shared)
2. Run `docker-compose -f docker-compose-local.yml up -d`
3. Access the application at http://localhost:3000
4. Develop and test features
5. When done, stop with `Ctrl+C` or `docker-compose down`

### Environment Variables
All necessary environment variables are configured in the docker-compose file.

### Database
- PostgreSQL runs on localhost:5432
- Database name: `todo_app`
- User: `postgres`
- Password: `password`

## Troubleshooting

### If containers fail to start:
1. Check if ports 3000, 8000, 5432 are free
2. Run: `docker-compose -f docker-compose-local.yml logs` to see logs

### If database connection fails:
1. Wait for database to initialize (takes ~30 seconds)
2. Restart the backend: `docker restart todo-backend-local`

## Stopping the Application

```bash
docker-compose -f docker-compose-local.yml down
```

To remove containers and volumes:
```bash
docker-compose -f docker-compose-local.yml down -v
```

## Sharing Updates

1. Colleagues push code changes to Git
2. Pull latest code: `git pull origin main`
3. Rebuild images if needed: `docker-compose -f docker-compose-local.yml build`
4. Restart: `docker-compose -f docker-compose-local.yml up -d`

Now your colleagues can work independently on their local machines!