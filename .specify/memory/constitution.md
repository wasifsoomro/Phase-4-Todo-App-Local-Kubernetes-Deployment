<!-- SYNC IMPACT REPORT:
Version change: 1.0.1 → 1.0.2
Modified principles: Phase 2 Full-Stack Web Application → Phase 3 AI Chatbot Integration with Natural Language Task Management using Cohere
Added sections: MCP Tools Requirements, Conversation Persistence Requirements, Cohere Agent Behavior Requirements, Database Schema Additions for Phase 3
Removed sections: None
Templates requiring updates: ✅ Updated / ⚠ pending: .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->
# hackathon-todo Constitution

## Core Principles

### Phase 3 AI Chatbot Integration with Natural Language Task Management using Cohere
Development of an AI-powered chatbot interface that transforms the Phase 2 full-stack app into a natural language task management system. Follow Agentic Dev Stack workflow strictly: Write/Update Spec → Generate Plan → Break into Tasks → Implement via Claude Code. No manual coding allowed. All development must reference specs with @specs/... and read relevant CLAUDE.md files before any action. Users interact with tasks via natural language (e.g., "Add a task to buy groceries tomorrow", "Delete task 5", "Show pending tasks").

### Monorepo Structure
Maintain a clear monorepo structure with frontend/, backend/, specs/, .spec-kit/config.yaml, and docker-compose.yml directories. All components must be organized within this structure with clear separation of concerns between frontend and backend code, including new AI/MCP components.

### Technology Stack Compliance
Use the specified technology stack exactly: Frontend - Custom chat UI (Next.js 16+ App Router, TypeScript, Tailwind CSS, shadcn/ui) or OpenAI ChatKit if preferred; Backend - Python FastAPI; AI Framework - Cohere API (Chat + Tool Use / function calling); MCP Server - Custom FastAPI endpoints (stateless tools for task operations); ORM - SQLModel; Database - Neon Serverless PostgreSQL (DATABASE_URL env var); Authentication - Better Auth with JWT (shared secret BETTER_AUTH_SECRET).

### Security-First Development
Enforce user isolation on EVERY operation: user_id from token MUST match {user_id} in path or tool call. Return 401 if no/invalid/expired token, 403 if user mismatch. All endpoints require JWT: Authorization: Bearer <token>. Prioritize security over convenience in all implementation decisions, especially for AI interactions and conversation persistence.

### API Contract Adherence
Implement API endpoints exactly as specified: GET /api/{user_id}/tasks (list, query params: status, sort), POST /api/{user_id}/tasks (create: title required, description optional), GET /api/{user_id}/tasks/{id} (details), PUT /api/{user_id}/tasks/{id} (update), DELETE /api/{user_id}/tasks/{id} (delete), PATCH /api/{user_id}/tasks/{id}/complete (toggle). Additionally implement: POST /api/{user_id}/chat (stateless chat endpoint with conversation persistence in DB). Any deviation must be explicitly approved.

### Type Safety and Validation
Use TypeScript and Pydantic models for strict type safety and validation throughout the application. All frontend components should use server components by default, with 'use client' only when needed. All backend endpoints should use Pydantic models for request/response validation with strict validation. MCP tools must validate user_id matches JWT token.

## Technology Stack Requirements

- Frontend: Custom chat UI (Next.js 16+ App Router, TypeScript, Tailwind CSS, shadcn/ui) or OpenAI ChatKit if preferred
- Backend: Python FastAPI
- AI Framework: Cohere API (Chat + Tool Use / function calling)
- MCP Server: Custom FastAPI endpoints (stateless tools for task operations)
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL (DATABASE_URL env var)
- Authentication: Better Auth with JWT (shared secret BETTER_AUTH_SECRET)
- Additional: Docker for containerization, docker-compose.yml for orchestration

## API Requirements

All API endpoints must follow the exact specifications:
- GET /api/{user_id}/tasks - List tasks with query params: status, sort
- POST /api/{user_id}/tasks - Create task (title required, description optional)
- GET /api/{user_id}/tasks/{id} - Get task details
- PUT /api/{user_id}/tasks/{id} - Update task
- DELETE /api/{user_id}/tasks/{id} - Delete task
- PATCH /api/{user_id}/tasks/{id}/complete - Toggle task completion
- POST /api/{user_id}/chat - Chat endpoint: stateless, persists conversation state in DB

Database schema for tasks table:
- id: int PK
- user_id: str FK to users.id
- title: str NOT NULL
- description: text NULL
- completed: bool default false
- created_at, updated_at: timestamp

Users table managed by Better Auth: id (str PK), email, name, created_at

## MCP Tools Requirements

Stateless, DB-backed tools called by Cohere agent:
- add_task: user_id (req), title (req), description (opt)
- list_tasks: user_id (req), status (opt: all/pending/completed)
- complete_task: user_id (req), task_id (req)
- delete_task: user_id (req), task_id (req)
- update_task: user_id (req), task_id (req), title/description (opt)

All tools must validate that user_id from JWT token matches the user_id parameter and return 403 if mismatched.

## Conversation Persistence Requirements

Stateless server with DB as single source of truth:
- conversations table: user_id (str), id (int), created_at (timestamp), updated_at (timestamp)
- messages table: user_id (str), id (int), conversation_id (int), role (user/assistant), content (text), created_at (timestamp)
- Fetch/store conversation history from DB on every request
- Conversation state must persist across server restarts

## Cohere Agent Behavior Requirements

- Parse natural language input from users
- Call appropriate MCP tool(s) based on user intent
- Confirm actions with friendly response to user
- Handle errors gracefully (task not found, invalid input, authentication failures)
- Maintain conversation context and history
- Return 401/403 errors appropriately for auth issues

## Security Requirements

- User isolation enforcement: user_id from token must match {user_id} in path for all operations
- JWT authentication required for all endpoints including chat and MCP tools
- Return 401 for no/invalid/expired token, 403 for user mismatch
- Use BETTER_AUTH_SECRET for JWT verification
- All API calls must include Authorization: Bearer <token> header
- Frontend must handle authentication state properly
- MCP tools must validate user identity against JWT token
- Conversation data must be isolated by user_id

## Development Workflow

- Always use Spec-Kit Plus: Reference specs with @specs/... (e.g., @specs/features/chatbot.md)
- Read relevant CLAUDE.md files before any action: Root CLAUDE.md, frontend/CLAUDE.md, backend/CLAUDE.md
- Output format: Always show plan → tasks → implementation steps with file paths
- Prioritize: Security → Type Safety → Natural Language Processing → Responsiveness → Accessibility
- Use server components by default (frontend), Pydantic + HTTPException (backend), Cohere API tools (AI layer)
- Reuse Phase 2 backend API for actual task CRUD operations where possible

## Governance

All development must comply with these constitutional principles. Any deviation from the specified technology stack, API contracts, security requirements, or AI integration requirements must be explicitly approved by the user. All pull requests and code reviews must verify compliance with these principles. The constitution supersedes all other development practices and guidelines. All Phase 2 rules (auth, endpoints, isolation, stack) remain in effect unless explicitly overridden here.

**Version**: 1.0.2 | **Ratified**: 2026-01-04 | **Last Amended**: 2026-01-20