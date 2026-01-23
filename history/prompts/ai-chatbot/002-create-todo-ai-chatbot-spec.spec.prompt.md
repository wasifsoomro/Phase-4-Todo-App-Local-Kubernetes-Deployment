---
id: 002
title: Create Todo AI Chatbot Spec
stage: spec
date: 2026-01-20
surface: agent
model: claude-sonnet-4-5-20250929
feature: ai-chatbot
branch: 002-ai-chatbot
user: user
command: /sp.specify
labels: [spec, ai, chatbot, todo, cohere]
links:
  spec: specs/002-ai-chatbot/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/002-ai-chatbot/spec.md
 - specs/002-ai-chatbot/checklists/requirements.md
tests:
 - none
---

## Prompt

```
/sp.specify
Create a detailed, comprehensive specification for Phase 3: Todo AI Chatbot in the hackathon-todo project.

Focus: Build a conversational AI chatbot interface that allows users to manage tasks using natural language commands, while reusing the Phase 2 full-stack backend (FastAPI, SQLModel, Neon PostgreSQL, Better Auth JWT).

Project Context:
- Monorepo: hackathon-todo
- Phase 2 already complete: frontend UI, backend API (/api/{user_id}/tasks...), JWT auth, user isolation, Neon DB
- Phase 3: Replace or augment button-based UI with a chatbot for all task CRUD operations
- AI: Use Cohere API for natural language understanding and tool/function calling
- Frontend: Custom chat UI (Next.js component) or OpenAI ChatKit if preferred
- Backend: Extend FastAPI with stateless chat endpoint /api/{user_id}/chat
- MCP: Custom stateless tools (add_task, list_tasks, complete_task, delete_task, update_task) that call Phase 2 endpoints
- Conversation state: Persisted in DB (conversations + messages tables)

Mandatory Requirements (NEVER compromise):
1. Authentication & Security:
   - Reuse Phase 2 Better Auth JWT — every chat request must include Bearer token
   - Backend verifies token, extracts user_id, enforces match with {user_id} in path
   - All tools filter by authenticated user_id (no cross-user access)

2. Chat Endpoint:
   - POST /api/{user_id}/chat
   - Request: { "message": string, "conversation_id": int optional }
   - Response: { "conversation_id": int, "response": string, "tool_calls": array }
   - Stateless: Fetch conversation history from DB, run Cohere, store new messages

3. Cohere Integration:
   - Use Cohere Chat API with tool calling (function calling)
   - Model: command-r-plus or suitable Cohere model
   - Tools: add_task, list_tasks, complete_task, delete_task, update_task (JSON schema as per Phase 3 doc)

4. MCP Tools (stateless, DB-backed):
   - add_task: user_id, title (req), description (opt)
   - list_tasks: user_id, status (opt: all/pending/completed)
   - complete_task: user_id, task_id (req)
   - delete_task: user_id, task_id (req)
   - update_task: user_id, task_id (req), title/description (opt)
   - Each tool calls corresponding Phase 2 REST endpoint

5. Conversation Persistence:
   - New tables: conversations (user_id, id, created_at, updated_at), messages (user_id, id, conversation_id, role, content, created_at)
   - Fetch history → send to Cohere → store user/assistant messages

6. User Experience:
   - Friendly confirmations (e.g., "Added task: Buy groceries. Anything else?")
   - Handle ambiguity: Ask for clarification (e.g., "Which task #5?")
   - Relative task references: Use list order (your 1st, 2nd task) instead of raw DB IDs
   - Error handling: Graceful (e.g., "Task not found — try title?")

Output Format (strict):
- User Stories (chatbot-focused, prioritized)
- Acceptance Criteria (detailed, testable for security/isolation)
- Chat Endpoint Specification (request/response)
- Cohere Integration & Tool Schema
- MCP Tools Specification (parameters, returns)
- Database Additions (tables, fields)
- Conversation Flow (stateless request cycle)
- Natural Language Command Examples
- File Structure Suggestion (frontend chat component, backend chat endpoint, tools)
- Required Dependencies (Cohere SDK, etc.)
- Final Acceptance Checklist

Make this specification complete, secure, and aligned with Phase 3 goals for a multi-user AI chatbot todo app that reuses Phase 2 backend.

Save this as @specs/features/chatbot.md
```

## Response snapshot

Created a comprehensive specification for the Todo AI Chatbot feature (specs/002-ai-chatbot/spec.md) that meets all the requirements:

1. Defined user stories for chatbot interaction and task management
2. Specified detailed acceptance criteria with security and functionality requirements
3. Detailed the chat endpoint specification with request/response formats
4. Provided complete Cohere integration and tool schemas
5. Described MCP tools with parameters and return values
6. Defined new database tables for conversation persistence
7. Outlined the conversation flow from user input to response
8. Included numerous natural language command examples
9. Suggested file structure for frontend and backend components
10. Listed required dependencies
11. Created a final acceptance checklist

The specification ensures user isolation, authentication, and reuse of Phase 2 backend while adding the AI chatbot functionality with Cohere integration.

## Outcome

- ✅ Impact: Comprehensive specification created for AI chatbot feature
- 🧪 Tests: none
- 📁 Files: Created specs/002-ai-chatbot/spec.md and specs/002-ai-chatbot/checklists/requirements.md
- 🔁 Next prompts: Proceed to planning phase with /sp.plan
- 🧠 Reflection: Specification covers all requirements from Phase 3 constitution while maintaining security and user isolation

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin implementation planning