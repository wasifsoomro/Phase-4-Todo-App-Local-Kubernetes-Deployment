#!/bin/bash
echo ""
echo "========================================"
echo "Starting Todo Chatbot Application Locally"
echo "========================================"
echo ""

echo "Building Docker images (if needed)..."
docker build -t todo-backend:latest -f docker/backend/Dockerfile docker/backend 2>/dev/null || echo "Backend image already exists"
docker build -t todo-frontend:latest -f docker/frontend/Dockerfile docker/frontend 2>/dev/null || echo "Frontend image already exists"

echo ""
echo "Starting services with Docker Compose..."
docker-compose -f docker-compose-local.yml up -d

echo ""
echo "Waiting for services to start..."
sleep 10

echo ""
echo "========================================"
echo "Application is now running!"
echo ""
echo "Frontend: http://localhost:3000"
echo "Backend:  http://localhost:8000"
echo "Docs:     http://localhost:8000/docs"
echo ""
echo "To stop: docker-compose -f docker-compose-local.yml down"
echo "========================================"
echo ""