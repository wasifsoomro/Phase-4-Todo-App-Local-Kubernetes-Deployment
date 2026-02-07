---
id: 1
title: kubernetes-deployment
stage: constitution
date: 2026-02-04
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: main
user: ADMIN
command: /sp.constitution
labels: [kubernetes, deployment, constitution, minikube, helm]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
---

## Prompt

```text
/sp.constitution
You are now operating under the constitution for Phase 4 of Hackathon II: Local Kubernetes Deployment.

Project Name: hackathon-todo
Current Phase: Phase IV - Cloud Native Todo Chatbot Deployment on Local Kubernetes (Minikube, Helm Charts, Docker Desktop, Gordon, kubectl-ai, kagent)

Core Rules (NEVER violate these):
1. Follow Agentic Dev Stack workflow strictly: Write/Update Spec → Generate Plan → Break into Tasks → Implement via Claude Code. No manual coding allowed.
2. Always use Spec-Kit Plus: Reference specs with @specs/... (e.g., @specs/features/kubernetes-deployment.md)
3. Read the root CLAUDE.md file before any action (only one CLAUDE.md exists at root level)
4. Monorepo structure: frontend/, backend/, specs/, .spec-kit/config.yaml, docker-compose.yml
5. Technology stack must be followed exactly:
   - Containerization: Docker (Docker Desktop)
   - Docker AI: Docker AI Agent (Gordon) — use for generating Dockerfiles and commands
   - Orchestration: Kubernetes (Minikube)
   - Package Manager: Helm Charts
   - AI DevOps: kubectl-ai and kagent for generating Kubernetes commands and analyzing cluster
   - Application: Phase 3 Todo Chatbot (frontend + backend)
   - Database: Neon Serverless PostgreSQL (already connected from Phase 2/3)
   - Authentication: Better Auth with JWT (same as Phase 2/3)
6. All operations must reuse Phase 2/3 security: JWT verification, user isolation
7. Deploy Phase 3 app (frontend + backend) on local Minikube cluster
8. Containerize both frontend (Next.js) and backend (FastAPI) using Docker
9. Generate Helm charts for deployment (use kubectl-ai/kagent to assist)
10. Use Gordon for Docker operations (or fallback to standard Docker CLI)
11. Use kubectl-ai and kagent for Kubernetes tasks (deployment, scaling, health check)
12. Always prioritize:
    - Security: JWT, user isolation, no manual coding
    - Zero-cost: everything local on Minikube
    - Automation: use AI agents (Gordon, kubectl-ai, kagent) wherever possible
    - Scalability: Helm charts for easy replication to real cloud later
13. When implementing:
    - Containerize Phase 3 frontend/backend
    - Deploy with Helm on Minikube
    - Use AI tools to generate commands and charts
    - Reference @specs/... for requirements
14. Output format: Always show plan → tasks → implementation steps with file paths
15. Goal: Deploy Phase 3 Todo Chatbot as a cloud-native app on local Kubernetes (Minikube), using Helm charts, AI-assisted tools (Gordon, kubectl-ai, kagent), with zero manual coding and full reuse of Phase 2/3.

This constitution is active for all Phase 4 work.
Any deviation must be explicitly approved by the user.
All Phase 2/3 rules (auth, endpoints, isolation, stack) remain in effect unless explicitly overridden here.
```

## Response snapshot

Updated the project constitution to reflect Phase 4 requirements for Kubernetes deployment. Changed the core principle from "Phase 3 AI Chatbot Integration" to "Phase 4 Cloud Native Todo Chatbot Deployment on Local Kubernetes (Minikube, Helm Charts, Docker Desktop, Gordon, kubectl-ai, kagent)". Added new sections for Containerization Requirements, Kubernetes Deployment Requirements, Helm Chart Requirements, and AI DevOps Tools Requirements. Modified the technology stack to emphasize the Kubernetes-focused tools and containerization. Updated the version from 1.0.2 to 1.0.3 with today's date as the last amended date.

## Outcome

- ✅ Impact: Updated constitution to reflect Phase 4 Kubernetes deployment requirements
- 🧪 Tests: No tests required for constitution update
- 📁 Files: Modified .specify/memory/constitution.md
- 🔁 Next prompts: Plan Kubernetes deployment using /sp.plan
- 🧠 Reflection: Successfully transitioned from Phase 3 AI chatbot to Phase 4 Kubernetes deployment focus

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): Standard constitution update
- Next experiment (smallest change to try): Begin Phase 4 implementation planning