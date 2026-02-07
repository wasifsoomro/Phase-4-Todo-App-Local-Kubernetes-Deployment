# Feature Specification: Phase 4: Local Kubernetes Deployment

**Feature Branch**: `1-kubernetes-deployment`
**Created**: 2026-02-04
**Status**: Draft
**Input**: User description: "Create a detailed, comprehensive specification for Phase 4: Local Kubernetes Deployment in the hackathon-todo project.

Focus: Deploy the Phase 3 Todo Chatbot (frontend + backend) on a local Kubernetes cluster using Minikube and Helm Charts, with AI-assisted tools (Gordon, kubectl-ai, kagent), zero manual coding, and full reuse of Phase 2/3.

Project Context:
- Monorepo: hackathon-todo
- Phase 2 complete: full-stack web app with Next.js frontend, FastAPI backend, Better Auth JWT, Neon PostgreSQL, user isolation
- Phase 3 complete: AI chatbot with Cohere (or Ollama fallback), chat endpoint /api/{user_id}/chat, MCP tools, conversation persistence
- Phase 4: Containerize Phase 3 app and deploy on local Minikube using Helm, with zero-cost, no cloud required

Mandatory Requirements (NEVER compromise):
1. Containerization:
   - Containerize frontend (Next.js) and backend (FastAPI) using Docker
   - Use Docker AI Agent (Gordon) to assist in generating Dockerfiles and commands
   - If Gordon unavailable (region/tier issue), use standard Docker CLI commands or ask Claude Code to generate them

2. Kubernetes Deployment:
   - Use Minikube as local Kubernetes cluster
   - Deploy frontend and backend as separate deployments/services
   - Expose frontend via port-forwarding or ingress (e.g., minikube service or ingress-nginx)
   - Use Helm Charts for packaging and deployment
   - Generate Helm charts using kubectl-ai and/or kagent

3. AI-Assisted Operations:
   - Use Gordon for Docker tasks (e.g., "generate Dockerfile for FastAPI backend")
   - Use kubectl-ai for Kubernetes commands (e.g., "deploy todo frontend with 2 replicas")
   - Use kagent for cluster analysis and optimization (e.g., "analyze cluster health")

4. Security & Reuse:
   - Reuse Phase 2/3 JWT auth, user isolation, Neon DB connection
   - Ensure all pods/services respect JWT verification
   - No changes to Phase 3 core logic — only deployment changes

5. Local Setup:
   - Everything runs on local machine (Minikube, Docker Desktop)
   - Zero-cost, no cloud required
   - Include port-forwarding or ingress for accessing frontend (e.g., http://localhost:3000)

Output Format (strict):
- User Stories (deployment-focused, prioritized)
- Acceptance Criteria (detailed, testable for local deployment)
- Containerization Specification (Dockerfiles for frontend/backend, with Gordon usage examples)
- Helm Chart Structure (values.yaml, templates/deployment.yaml, service.yaml, ingress.yaml)
- AI Tool Usage Examples (Gordon, kubectl-ai, kagent commands)
- Minikube Setup & Deployment Flow (step-by-step commands)
- File Structure Suggestion (docker/, charts/todo-app/, k8s/)
- Required Dependencies & Install Commands (Docker, Minikube, Helm, kubectl-ai, kagent)
- Final Acceptance Checklist

Make this specification complete, secure, zero-cost, and aligned with Phase 4 goals for a cloud-native local deployment of the Phase 3 Todo Chatbot, fully reusing Phase 2/3."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Containerize Phase 3 Todo Chatbot Application (Priority: P1)

As a developer, I want to containerize both the frontend (Next.js) and backend (FastAPI) components of the Phase 3 Todo Chatbot application so that they can be deployed in a Kubernetes environment. The containerization should preserve all existing functionality including JWT authentication, user isolation, and database connections.

**Why this priority**: This is the foundational step that enables all subsequent Kubernetes deployment activities. Without properly containerized applications, no further deployment can occur.

**Independent Test**: Can be fully tested by building Docker images for both frontend and backend, verifying that they start correctly and maintain all original functionality when run locally in containers.

**Acceptance Scenarios**:

1. **Given** Docker is installed locally, **When** I run the containerization process, **Then** both frontend and backend applications are successfully packaged into Docker images with all dependencies included.

2. **Given** Docker images are built for frontend and backend, **When** I run the containers locally, **Then** the applications start correctly and maintain all original functionality including JWT authentication and database connectivity.

3. **Given** Docker images with AI-generated configurations, **When** I inspect the images, **Then** they follow security best practices with minimal attack surface and proper environment variable handling.

---

### User Story 2 - Deploy Containerized Applications to Minikube Cluster (Priority: P1)

As a developer, I want to deploy the containerized Todo Chatbot application to a local Minikube cluster so that I can run the application in a Kubernetes environment that mimics production. The deployment should maintain all existing functionality including user authentication and data isolation.

**Why this priority**: This is the core objective of Phase 4 - moving from a traditional deployment to a cloud-native Kubernetes deployment. This enables scalability and operational benefits.

**Independent Test**: Can be fully tested by successfully deploying the application to Minikube and verifying that users can access the application through exposed services.

**Acceptance Scenarios**:

1. **Given** Minikube is running locally, **When** I deploy the application using Kubernetes manifests, **Then** both frontend and backend pods start successfully and are accessible via Kubernetes services.

2. **Given** Application is deployed in Minikube, **When** I access the frontend service, **Then** I can interact with the Todo Chatbot application as expected with full functionality.

3. **Given** Application is running in Kubernetes, **When** I verify authentication mechanisms, **Then** JWT verification and user isolation continue to function as they did in previous phases.

---

### User Story 3 - Package and Deploy with Helm Charts (Priority: P2)

As a developer, I want to package the Todo Chatbot application using Helm charts so that I can manage the deployment with versioned, configurable packages. This will enable easier upgrades, rollbacks, and parameterized deployments.

**Why this priority**: While the basic deployment works, Helm provides essential operational benefits for managing Kubernetes applications including version control, templating, and upgrade capabilities.

**Independent Test**: Can be fully tested by installing the application via Helm chart and verifying that it functions identically to the manifest-based deployment.

**Acceptance Scenarios**:

1. **Given** Helm is installed locally, **When** I install the Todo Chatbot application using the Helm chart, **Then** all Kubernetes resources are created correctly and the application functions as expected.

2. **Given** Helm chart is installed, **When** I upgrade the chart with new parameters, **Then** the application updates without losing data or functionality.

3. **Given** Helm chart is deployed, **When** I uninstall the release, **Then** all associated resources are properly cleaned up.

---

### User Story 4 - Leverage AI Tools for Kubernetes Operations (Priority: P2)

As a developer, I want to use AI-assisted tools (Gordon, kubectl-ai, kagent) for Docker and Kubernetes operations so that I can automate and optimize the deployment process while reducing manual configuration errors.

**Why this priority**: This aligns with the goal of zero manual coding and automation, making the deployment process more efficient and less error-prone.

**Independent Test**: Can be fully tested by using AI tools to generate Dockerfiles and Kubernetes manifests, then verifying that the resulting configurations work correctly.

**Acceptance Scenarios**:

1. **Given** Gordon is available, **When** I request Dockerfile generation, **Then** appropriate Dockerfiles are generated for both frontend and backend with optimal configurations.

2. **Given** kubectl-ai is available, **When** I request deployment manifests, **Then** properly configured Kubernetes YAML files are generated that follow best practices.

3. **Given** kagent is available, **When** I request cluster analysis, **Then** insights about the deployment are provided that help optimize performance and resource usage.

---

### User Story 5 - Enable Local Access and Testing (Priority: P3)

As a developer, I want to access the deployed application locally so that I can verify the deployment worked correctly and test all functionality in the Kubernetes environment.

**Why this priority**: Essential for validating that the deployment was successful and that all features work as expected in the new environment.

**Independent Test**: Can be fully tested by accessing the application through port forwarding or ingress and performing functional tests.

**Acceptance Scenarios**:

1. **Given** Application is deployed in Minikube, **When** I access the frontend via local URL, **Then** the Todo Chatbot interface loads correctly and all features work as expected.

2. **Given** Application is running in Kubernetes, **When** I perform API requests, **Then** they are properly authenticated and return expected responses with user isolation maintained.

### Edge Cases

- What happens when Minikube runs out of resources during deployment?
- How does the system handle network interruptions during Docker image pulls?
- What occurs when the Neon PostgreSQL connection is temporarily unavailable in the Kubernetes environment?
- How does the system handle pod restarts and maintain session continuity?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST containerize the Next.js frontend application using Docker with proper environment variable handling
- **FR-002**: System MUST containerize the FastAPI backend application using Docker with proper environment variable handling
- **FR-003**: System MUST deploy the containerized applications to a local Minikube Kubernetes cluster
- **FR-004**: System MUST expose the frontend application via a service or ingress accessible locally
- **FR-005**: System MUST maintain JWT authentication and user isolation functionality in the Kubernetes deployment
- **FR-006**: System MUST connect to the existing Neon PostgreSQL database from Kubernetes pods
- **FR-007**: System MUST package the deployment using Helm charts for versioned management
- **FR-008**: System MUST support parameterized Helm chart installation with configurable resource limits
- **FR-009**: System MUST use AI-assisted tools (Gordon, kubectl-ai, kagent) for Docker and Kubernetes configuration generation
- **FR-010**: System MUST provide local access to the deployed application for testing and validation
- **FR-011**: System MUST maintain all existing Phase 2/3 functionality without regression
- **FR-012**: System MUST follow security best practices for containerized applications in Kubernetes

### Containerization Specification

- **Frontend Dockerfile**: Must use multi-stage build with Node.js 20+ LTS, install dependencies with npm ci, copy build files, expose port 3000, and run as non-root user
- **Backend Dockerfile**: Must use Python 3.11+ base image, install dependencies with pip, copy source code, expose port 8000, and run as non-root user
- **Environment Variables**: Both containers must accept DATABASE_URL, BETTER_AUTH_SECRET, NEXT_PUBLIC_API_BASE_URL, and other necessary configuration via environment variables
- **Security**: Docker images must follow security best practices including minimal base images, non-root users, and vulnerability scanning

### Helm Chart Structure

- **Chart.yaml**: Must define chart metadata including name, version, appVersion, and description
- **values.yaml**: Must include configurable parameters for image tags, resource limits, replica counts, environment variables, and service configurations
- **templates/deployment.yaml**: Must define Kubernetes Deployment resources for both frontend and backend with proper labels and selectors
- **templates/service.yaml**: Must define Services to expose frontend and backend within the cluster
- **templates/ingress.yaml**: Must define Ingress resource to expose frontend externally via localhost
- **templates/secrets.yaml**: Must define Secret resource for sensitive configuration (if needed)

### AI Tool Usage Examples

- **Gordon Commands**:
  - "Generate a secure Dockerfile for a Next.js frontend application"
  - "Create an optimized Dockerfile for a Python FastAPI backend"
  - "Generate Docker Compose file for local development with the todo app"
- **kubectl-ai Commands**:
  - "Deploy a Next.js frontend with 2 replicas to namespace todo-app"
  - "Create a service to expose the backend on port 8000"
  - "Generate ingress configuration for localhost access to the frontend"
  - "Scale the frontend deployment to 3 replicas"
- **kagent Commands**:
  - "Analyze the current cluster health and resource utilization"
  - "Identify potential security issues in the deployment configuration"
  - "Recommend resource optimizations for the application"

### File Structure Suggestion

```
hackathon-todo/
├── docker/
│   ├── frontend/
│   │   └── Dockerfile
│   └── backend/
│       └── Dockerfile
├── charts/
│   └── todo-app/
│       ├── Chart.yaml
│       ├── values.yaml
│       └── templates/
│           ├── deployment-frontend.yaml
│           ├── deployment-backend.yaml
│           ├── service-frontend.yaml
│           ├── service-backend.yaml
│           └── ingress.yaml
├── k8s/
│   ├── deployment-frontend.yaml
│   ├── deployment-backend.yaml
│   ├── service-frontend.yaml
│   ├── service-backend.yaml
│   └── ingress.yaml
├── frontend/
├── backend/
└── specs/
    └── 1-kubernetes-deployment/
```

### Required Dependencies & Install Commands

- **Docker Desktop**: Install from docker.com (version 24.0+)
- **Minikube**: `brew install minikube` or `choco install minikube` (version 1.30+)
- **kubectl**: `brew install kubectl` or `choco install kubernetes-cli` (version 1.28+)
- **Helm**: `brew install helm` or `choco install kubernetes-helm` (version 3.12+)
- **kubectl-ai**: `pip install kubectl-ai` or install via plugin manager
- **Gordon (Docker AI Agent)**: Access through Docker Desktop AI features or Docker CLI
- **kagent**: Installation instructions from kagent GitHub repository

### Minikube Setup & Deployment Flow

1. Start Minikube: `minikube start --cpus=4 --memory=8192 --disk-size=40g`
2. Verify cluster: `kubectl cluster-info`
3. Build Docker images: `docker build -t todo-frontend:latest ./docker/frontend` and `docker build -t todo-backend:latest ./docker/backend`
4. Tag images for Minikube: `docker tag todo-frontend:latest localhost:5000/todo-frontend:latest` and `docker tag todo-backend:latest localhost:5000/todo-backend:latest`
5. Push images to Minikube registry: `minikube image load todo-frontend:latest` and `minikube image load todo-backend:latest`
6. Install Helm chart: `helm install todo-app ./charts/todo-app --namespace todo-app --create-namespace`
7. Verify deployment: `kubectl get pods -n todo-app`
8. Access application: `minikube service todo-frontend-service -n todo-app --url`

### Final Acceptance Checklist

- [ ] Docker images successfully built for both frontend and backend
- [ ] Minikube cluster running with adequate resources
- [ ] Helm chart created with proper templates and values
- [ ] Application deployed successfully to Minikube
- [ ] Frontend accessible via local URL
- [ ] Backend API endpoints accessible from frontend
- [ ] JWT authentication working correctly
- [ ] User isolation maintained (users can only access their own data)
- [ ] Database connectivity established from Kubernetes pods
- [ ] AI tools successfully used for Docker/Kubernetes configuration
- [ ] Helm upgrade/rollback functionality tested
- [ ] Resource limits and requests properly configured
- [ ] Security best practices implemented
- [ ] All Phase 3 functionality preserved in Kubernetes deployment

### Key Entities *(include if feature involves data)*

- **Todo Chatbot Application**: The combined frontend and backend system that provides AI-powered task management functionality, including the Next.js UI and FastAPI backend with Cohere integration
- **Kubernetes Resources**: Deployment, Service, and Ingress objects that define how the application runs in the cluster
- **Helm Chart**: Packaged Kubernetes application with configurable parameters, templates, and values
- **Container Images**: Docker images containing the compiled frontend and backend applications with all dependencies

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully deploy the Todo Chatbot application to a local Minikube cluster with a single Helm command
- **SC-002**: Application maintains 100% functional parity with Phase 3 deployment including all authentication and user isolation features
- **SC-003**: Deployment process completes within 10 minutes from clean environment to fully functional application
- **SC-004**: Users can access the application via local URL (e.g., http://localhost:3000) and interact with all features normally
- **SC-005**: AI-assisted tools (Gordon, kubectl-ai, kagent) successfully generate 90% of required configuration files without manual intervention
- **SC-006**: Helm chart supports configurable parameters for resource allocation, replica counts, and environment variables
- **SC-007**: Deployment can be cleanly uninstalled removing all Kubernetes resources without leaving orphaned components