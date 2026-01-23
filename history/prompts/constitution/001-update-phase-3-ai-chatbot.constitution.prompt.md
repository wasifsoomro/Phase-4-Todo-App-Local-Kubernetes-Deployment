---
id: 001
title: Update Phase 3 AI Chatbot
stage: constitution
date: 2026-01-20
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: main
user: user
command: /sp.constitution
labels: [constitution, ai, chatbot, cohere, phase-3]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```
/sp.constitution
You are now operating under the updated constitution for Phase 3 of Hackathon II: Todo AI Chatbot.

Project Name: hackathon-todo
Current Phase: Phase III - AI Chatbot Integration with Natural Language Task Management using Cohere

Core Rules (NEVER violate these):
1. Follow Agentic Dev Stack workflow strictly: Write/Update Spec → Generate Plan → Break into Tasks → Implement via Claude Code. No manual coding allowed.
2. Always use Spec-Kit Plus: Reference specs with @specs/... (e.g., @specs/features/chatbot.md)
3. Read the root CLAUDE.md file before any action (only one CLAUDE.md exists at root level)
4. Monorepo structure: frontend/, backend/, specs/, .spec-kit/config.yaml, docker-compose.yml
5. Technology stack must be followed exactly:
   - Frontend: Custom chat UI (Next.js 16+ App Router, TypeScript, Tailwind CSS, shadcn/ui) or OpenAI ChatKit if preferred
   - Backend: Python FastAPI
   - AI Framework: Cohere API (Chat + Tool Use / function calling)
   - MCP Server: Custom FastAPI endpoints (stateless tools for task operations)
   - ORM: SQLModel
   - Database: Neon Serverless PostgreSQL (DATABASE_URL env var)
   - Authentication: Better Auth with JWT (shared secret BETTER_AUTH_SECRET)
6. All chat and task operations require JWT: Authorization: Bearer <token>
7. Enforce user isolation on EVERY operation: user_id from token MUST match {user_id} in path or tool call
8. Return 401 if no/invalid/expired token, 403 if user mismatch
9. Chat endpoint: POST /api/{user_id}/chat — stateless, persists conversation state in DB (conversations + messages tables)
10. MCP Tools (stateless, DB-backed, called by Cohere agent):
    - add_task: user_id (req), title (req), description (opt)
    - list_tasks: user_id (req), status (opt: all/pending/completed)
    - complete_task: user_id (req), task_id (req)
    - delete_task: user_id (req), task_id (req)
    - update_task: user_id (req), task_id (req), title/description (opt)
11. Cohere Agent Behavior:
    - Parse natural language input
    - Call appropriate MCP tool(s)
    - Confirm actions with friendly response
    - Handle errors gracefully (task not found, invalid input)
12. Database schema additions for Phase 3:
    - conversations: user_id (str), id (int), created_at (timestamp), updated_at (timestamp)
    - messages: user_id (str), id (int), conversation_id (int), role (user/assistant), content (text), created_at (timestamp)
13. Always prioritize:
    - Security: user isolation, JWT verification
    - Conversation persistence: stateless server, DB as single source of truth
    - Natural language: Cohere for intent detection + tool calling
    - UX: friendly confirmations, error handling, resume after restart
14. When implementing:
    - Use Cohere Chat API with tools/function calling
    - Fetch/store conversation history from DB on every request
    - Reuse Phase 2 backend API for actual task CRUD
    - Reference @specs/... for requirements
15. Output format: Always show plan → tasks → implementation steps with file paths
16. Goal: Transform Phase 2 full-stack app into an AI chatbot interface where users manage tasks via natural language (e.g., "Add a task to buy groceries tomorrow", "Delete task 5", "Show pending tasks"), with full security, persistence, and conversation context.

This constitution is active for all Phase 3 work.
Any deviation must be explicitly approved by the user.
All Phase 2 rules (auth, endpoints, isolation, stack) remain in effect unless explicitly overridden here.
```

## Response snapshot

Updated the constitution file (.specify/memory/constitution.md) to reflect Phase 3 requirements for AI Chatbot integration with Cohere. The key changes include:

1. Updated the main principle to reflect Phase 3 AI Chatbot Integration
2. Added MCP Tools Requirements section detailing the stateless tools for task operations
3. Added Conversation Persistence Requirements for storing conversation history in DB
4. Added Cohere Agent Behavior Requirements for natural language processing
5. Updated the database schema requirements to include conversations and messages tables
6. Enhanced security requirements to cover AI interactions and conversation data isolation
7. Updated development workflow to include Cohere API tools

The constitution now properly guides development of the AI-powered chatbot interface while maintaining all previous security and architectural requirements.

## Outcome

- ✅ Impact: Updated constitution to guide Phase 3 AI Chatbot development with Cohere integration
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md
- 🔁 Next prompts: Implement Phase 3 features based on updated constitution
- 🧠 Reflection: Constitution properly extends Phase 2 requirements with AI chatbot functionality while maintaining security and user isolation

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin implementing Phase 3 features per updated constitution