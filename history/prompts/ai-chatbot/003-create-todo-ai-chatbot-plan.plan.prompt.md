---
id: 003
title: Create Todo AI Chatbot Plan
stage: plan
date: 2026-01-20
surface: agent
model: claude-sonnet-4-5-20250929
feature: ai-chatbot
branch: 002-ai-chatbot
user: user
command: /sp.plan
labels: [plan, ai, chatbot, todo, cohere]
links:
  spec: specs/002-ai-chatbot/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/002-ai-chatbot/plan.md
tests:
 - none
---

## Prompt

```
/sp.plan @specs/features/chatbot.md

Create a detailed, step-by-step development plan for Phase 3: Todo AI Chatbot in the hackathon-todo project, based strictly on the specification @specs/features/chatbot.md.

Focus: Build a conversational AI chatbot interface using Cohere API, reusing Phase 2 backend (FastAPI, SQLModel, Neon DB, JWT auth). Enable natural language task management (CRUD) via chat while keeping all Phase 2 security and isolation.

Core Requirements for the Plan:
- Follow Agentic Dev Stack strictly: Spec → Plan → Tasks → Implement
- Use monorepo structure: frontend/ (chat UI), backend/ (chat endpoint + Cohere + MCP tools)
- Prioritize security: JWT verification, user isolation in every tool call
- Reuse Phase 2 endpoints and DB for actual task operations
- Stateless design: chat endpoint fetches/stores history from DB each request
- Use Cohere Chat API with tool calling (function calling) for intent + tool selection
- Add new DB tables: conversations, messages
- Frontend: Custom chat UI (Next.js component) — input box + message list
- Tools: add_task, list_tasks, complete_task, delete_task, update_task (call Phase 2 APIs)
- Agent behavior: Parse input → call tool(s) → confirm → return friendly response

Plan Structure (strict output format):
1. High-Level Overview (1-2 sentences)
2. Numbered Phases (e.g. 1. Database Additions & Migrations, 2. Cohere Setup & API Key, 3. MCP Tools Implementation, 4. Chat Endpoint, 5. Chatbot Frontend UI, 6. Integration & Testing)
   - For each phase: 3-7 concrete steps
   - Note dependencies (e.g. DB tables before tools)
3. Atomic Task List (10-20 small tasks total)
   - Tag each task with [backend], [frontend], [integration], [ai], or [test]
   - Include exact file paths (e.g., backend/routes/chat.py, frontend/components/ChatWindow.tsx)
   - Phrase tasks as actionable: "Create...", "Implement...", "Add..."
   - Prioritize: DB → Cohere config → tools → endpoint → frontend → testing
4. Next Steps Recommendation (which task to start first)

Make this plan so clear, organized, and secure that implementation will produce a fully functional AI chatbot that reuses Phase 2 backend perfectly for hackathon judging.

Output the plan now.
```

## Response snapshot

Created a comprehensive development plan for the Todo AI Chatbot feature that follows the required structure:

1. High-Level Overview: Brief description of developing a conversational AI chatbot with Cohere API
2. Numbered Phases: Six phases covering database, Cohere setup, MCP tools, chat endpoint, frontend UI, and integration/testing
3. Atomic Task List: 20 specific tasks tagged with [backend], [frontend], [integration], [ai], or [test] and including exact file paths
4. Next Steps Recommendation: Clear guidance to start with database models

The plan prioritizes security, user isolation, and reuse of Phase 2 backend while organizing the implementation in logical dependency order.

## Outcome

- ✅ Impact: Comprehensive development plan created for AI chatbot feature
- 🧪 Tests: none
- 📁 Files: Created specs/002-ai-chatbot/plan.md
- 🔁 Next prompts: Proceed to task generation with /sp.tasks
- 🧠 Reflection: Plan follows dependency order and covers all required components

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Generate atomic tasks from plan