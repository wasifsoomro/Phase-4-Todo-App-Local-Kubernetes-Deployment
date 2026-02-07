---
id: 2
title: kubernetes-specification
stage: spec
date: 2026-02-04
surface: agent
model: claude-sonnet-4-5-20250929
feature: kubernetes-deployment
branch: 1-kubernetes-deployment
user: ADMIN
command: /sp.specify
labels: [kubernetes, specification, deployment, containerization, helm]
links:
  spec: specs/1-kubernetes-deployment/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/1-kubernetes-deployment/spec.md
 - specs/1-kubernetes-deployment/checklists/requirements.md
tests:
---

## Prompt

```text
Create a detailed, comprehensive specification for Phase 4: Local Kubernetes Deployment in the hackathon-todo project.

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

Make this specification complete, secure, zero-cost, and aligned with Phase 4 goals for a cloud-native local deployment of the Phase 3 Todo Chatbot, fully reusing Phase 2/3.
```

## Response snapshot

Created comprehensive specification for Phase 4: Local Kubernetes Deployment. The specification includes all required sections: user stories with priorities (containerization, deployment, Helm charts, AI tools, local access), functional requirements, containerization specification with Dockerfile requirements, Helm chart structure with all necessary templates, AI tool usage examples for Gordon, kubectl-ai, and kagent, file structure suggestion, required dependencies and install commands, Minikube setup and deployment flow, and a detailed acceptance checklist. The specification maintains all security requirements from Phase 2/3 including JWT authentication and user isolation while focusing on the Kubernetes deployment objectives.

## Outcome

- ✅ Impact: Created complete specification for Kubernetes deployment of Todo Chatbot application
- 🧪 Tests: No tests required for specification creation
- 📁 Files: Created specs/1-kubernetes-deployment/spec.md and specs/1-kubernetes-deployment/checklists/requirements.md
- 🔁 Next prompts: Plan the Kubernetes deployment implementation using /sp.plan
- 🧠 Reflection: Specification covers all required aspects including containerization, Helm charts, AI tools, and maintains security from previous phases

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): Standard specification creation
- Next experiment (smallest change to try): Begin planning the Kubernetes deployment