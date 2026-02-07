<!-- SYNC IMPACT REPORT:
Version change: 1.0.2 → 1.0.3
Modified principles: Phase 3 AI Chatbot Integration with Natural Language Task Management using Cohere → Phase 4 Cloud Native Todo Chatbot Deployment on Local Kubernetes (Minikube, Helm Charts, Docker Desktop, Gordon, kubectl-ai, kagent)
Added sections: Kubernetes Deployment Requirements, Helm Chart Requirements, AI DevOps Tools Requirements, Containerization Requirements
Removed sections: MCP Tools Requirements, Conversation Persistence Requirements, Cohere Agent Behavior Requirements (moved to Phase 3 legacy)
Templates requiring updates: ✅ Updated: .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->
# hackathon-todo Constitution

## Core Principles

### Phase 4 Cloud Native Todo Chatbot Deployment on Local Kubernetes (Minikube, Helm Charts, Docker Desktop, Gordon, kubectl-ai, kagent)
Deployment of the Phase 3 AI-powered todo chatbot as a cloud-native application on local Kubernetes infrastructure. Follow Agentic Dev Stack workflow strictly: Write/Update Spec → Generate Plan → Break into Tasks → Implement via Claude Code. No manual coding allowed. All development must reference specs with @specs/... and read relevant CLAUDE.md files before any action. Deploy Phase 3 app (frontend + backend) on local Minikube cluster using Helm charts, AI-assisted tools (Gordon, kubectl-ai, kagent), with zero manual coding and full reuse of Phase 2/3.

### Monorepo Structure
Maintain a clear monorepo structure with frontend/, backend/, specs/, .spec-kit/config.yaml, and docker-compose.yml directories. All components must be organized within this structure with clear separation of concerns between frontend and backend code, including new Kubernetes and containerization components.

### Technology Stack Compliance
Use the specified technology stack exactly: Containerization - Docker (Docker Desktop), Docker AI Agent (Gordon) for generating Dockerfiles and commands; Orchestration - Kubernetes (Minikube); Package Manager - Helm Charts; AI DevOps - kubectl-ai and kagent for generating Kubernetes commands and analyzing cluster; Application - Phase 3 Todo Chatbot (frontend + backend); Database - Neon Serverless PostgreSQL (already connected from Phase 2/3); Authentication - Better Auth with JWT (same as Phase 2/3). All operations must reuse Phase 2/3 security: JWT verification, user isolation.

### Security-First Development
Enforce user isolation on EVERY operation: user_id from token MUST match {user_id} in path or tool call. Return 401 if no/invalid/expired token, 403 if user mismatch. All endpoints require JWT: Authorization: Bearer <token>. Prioritize security over convenience in all implementation decisions, especially for Kubernetes deployments and containerized services.

### API Contract Adherence
Implement API endpoints exactly as specified: GET /api/{user_id}/tasks (list, query params: status, sort), POST /api/{user_id}/tasks (create: title required, description optional), GET /api/{user_id}/tasks/{id} (details), PUT /api/{user_id}/tasks/{id} (update), DELETE /api/{user_id}/tasks/{id} (delete), PATCH /api/{user_id}/tasks/{id}/complete (toggle). Additionally implement: POST /api/{user_id}/chat (stateless chat endpoint with conversation persistence in DB). Any deviation must be explicitly approved.

### Type Safety and Validation
Use TypeScript and Pydantic models for strict type safety and validation throughout the application. All frontend components should use server components by default, with 'use client' only when needed. All backend endpoints should use Pydantic models for request/response validation with strict validation. MCP tools must validate user_id matches JWT token.

## Technology Stack Requirements

- Containerization: Docker (Docker Desktop)
- Docker AI: Docker AI Agent (Gordon) — use for generating Dockerfiles and commands
- Orchestration: Kubernetes (Minikube)
- Package Manager: Helm Charts
- AI DevOps: kubectl-ai and kagent for generating Kubernetes commands and analyzing cluster
- Application: Phase 3 Todo Chatbot (frontend + backend)
- Database: Neon Serverless PostgreSQL (already connected from Phase 2/3)
- Authentication: Better Auth with JWT (same as Phase 2/3)
- Additional: AI tools for generating commands and charts (Gordon, kubectl-ai, kagent)

## Containerization Requirements

- Containerize both frontend (Next.js) and backend (FastAPI) using Docker
- Use Gordon for Docker operations (or fallback to standard Docker CLI)
- Generate Dockerfiles for both frontend and backend applications
- Ensure containers are lightweight and production-ready
- Maintain security best practices in container builds

## Kubernetes Deployment Requirements

- Deploy Phase 3 app (frontend + backend) on local Minikube cluster
- Use kubectl-ai and kagent for Kubernetes tasks (deployment, scaling, health check)
- Configure proper resource limits and requests
- Set up service discovery between frontend and backend
- Implement proper networking and ingress configurations
- Ensure security best practices for Kubernetes deployment

## Helm Chart Requirements

- Generate Helm charts for deployment (use kubectl-ai/kagent to assist)
- Use Helm charts for easy replication to real cloud later
- Include proper configuration for environment variables
- Implement upgrade and rollback strategies
- Ensure charts are parameterizable for different environments

## AI DevOps Tools Requirements

- Use Gordon for Docker operations (generating Dockerfiles and commands)
- Use kubectl-ai and kagent for Kubernetes tasks (deployment, scaling, health check)
- Leverage AI tools to generate commands and charts wherever possible
- Automate as much of the deployment process as possible
- Use AI agents for cluster analysis and troubleshooting

## Security Requirements

- User isolation enforcement: user_id from token must match {user_id} in path for all operations
- JWT authentication required for all endpoints including chat and MCP tools
- Return 401 for no/invalid/expired token, 403 for user mismatch
- Use BETTER_AUTH_SECRET for JWT verification
- All API calls must include Authorization: Bearer <token> header
- Frontend must handle authentication state properly
- MCP tools must validate user identity against JWT token
- Conversation data must be isolated by user_id
- Kubernetes security best practices: RBAC, network policies, secure configurations

## Development Workflow

- Always use Spec-Kit Plus: Reference specs with @specs/... (e.g., @specs/features/kubernetes-deployment.md)
- Read relevant CLAUDE.md files before any action: Root CLAUDE.md, frontend/CLAUDE.md, backend/CLAUDE.md
- Output format: Always show plan → tasks → implementation steps with file paths
- Prioritize: Security → Containerization → Kubernetes Deployment → Automation → Scalability
- Use AI agents (Gordon, kubectl-ai, kagent) wherever possible
- Reuse Phase 2/3 backend API for actual task CRUD operations where possible

## Governance

All development must comply with these constitutional principles. Any deviation from the specified technology stack, API contracts, security requirements, or Kubernetes deployment requirements must be explicitly approved by the user. All pull requests and code reviews must verify compliance with these principles. The constitution supersedes all other development practices and guidelines. All Phase 2/3 rules (auth, endpoints, isolation, stack) remain in effect unless explicitly overridden here.

**Version**: 1.0.3 | **Ratified**: 2026-01-04 | **Last Amended**: 2026-02-04