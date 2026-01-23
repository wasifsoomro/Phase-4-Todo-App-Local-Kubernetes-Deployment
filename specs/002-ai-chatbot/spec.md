# Todo AI Chatbot Feature Specification

## Overview

This specification describes the implementation of an AI chatbot interface for the Todo application that allows users to manage tasks using natural language commands. The feature will reuse the existing Phase 2 backend infrastructure while adding a conversational AI layer powered by Cohere.

## User Stories

1. **Primary Chatbot User**: As a user, I want to manage my tasks through natural language commands so that I don't have to click buttons or navigate menus.

2. **Task Management via Chat**: As a user, I want to add, update, delete, and view my tasks using conversational commands like "Add a task to buy groceries tomorrow" or "Mark task 3 as complete".

3. **Persistent Conversations**: As a user, I want my conversation history with the chatbot to be saved so that I can continue my task management across sessions.

4. **Secure Access**: As a user, I want my tasks to be securely isolated from other users so that my personal task data remains private.

5. **Natural Language Understanding**: As a user, I want the chatbot to understand various ways of expressing the same intent (e.g., "finish task 5", "complete task 5", "mark task 5 as done").

## Acceptance Criteria

### Functional Requirements

1. **Authentication & Security**
   - All chat requests must include a valid JWT token from Better Auth
   - The system must verify that the user_id in the token matches the user_id in the path
   - Tools must filter tasks by authenticated user_id to prevent cross-user access
   - Unauthorized requests must return 401 or 403 status codes appropriately

2. **Chat Endpoint**
   - POST /api/{user_id}/chat must accept a message string and optional conversation_id
   - The endpoint must return a conversation_id, response string, and tool_calls array
   - The endpoint must be stateless, fetching conversation history from DB on each request

3. **Cohere Integration**
   - The system must use Cohere Chat API with tool calling capabilities
   - The system must recognize intent and call appropriate tools based on user input
   - The system must handle multiple tool calls in sequence if needed

4. **MCP Tools**
   - add_task: Accept user_id, title (required), description (optional)
   - list_tasks: Accept user_id, status (optional: all/pending/completed)
   - complete_task: Accept user_id, task_id (required)
   - delete_task: Accept user_id, task_id (required)
   - update_task: Accept user_id, task_id (required), title/description (optional)

5. **Conversation Persistence**
   - The system must store conversation history in DB with conversations and messages tables
   - Each user's conversations must be isolated from other users
   - Conversation context must be maintained across multiple requests

6. **User Experience**
   - The system must provide friendly confirmations (e.g., "Added task: Buy groceries. Anything else?")
   - The system must handle ambiguity by asking for clarification
   - The system must use relative task references (1st, 2nd task) instead of raw DB IDs
   - The system must handle errors gracefully with user-friendly messages

### Non-Functional Requirements

1. **Performance**: Chat responses should be delivered within 5 seconds under normal load
2. **Security**: All user data must be properly isolated and protected
3. **Reliability**: The chatbot should maintain 99% uptime during business hours
4. **Scalability**: The system should handle up to 1000 concurrent users

## Chat Endpoint Specification

### Request Format
```
POST /api/{user_id}/chat
Headers:
  Authorization: Bearer <jwt_token>

Body:
{
  "message": "string",
  "conversation_id": "integer (optional)"
}
```

### Response Format
```
{
  "conversation_id": "integer",
  "response": "string",
  "tool_calls": "array of objects"
}
```

## Cohere Integration & Tool Schema

### Cohere Configuration
- Model: command-r-plus or suitable Cohere model
- Tool calling enabled for function execution
- System prompt optimized for task management

### Tool Definitions

#### add_task
```json
{
  "name": "add_task",
  "description": "Add a new task for the user",
  "parameters": {
    "type": "object",
    "properties": {
      "user_id": {"type": "string", "description": "The user's ID"},
      "title": {"type": "string", "description": "The task title"},
      "description": {"type": "string", "description": "Optional task description"}
    },
    "required": ["user_id", "title"]
  }
}
```

#### list_tasks
```json
{
  "name": "list_tasks",
  "description": "List tasks for the user",
  "parameters": {
    "type": "object",
    "properties": {
      "user_id": {"type": "string", "description": "The user's ID"},
      "status": {"type": "string", "enum": ["all", "pending", "completed"], "description": "Filter tasks by status (optional)"}
    },
    "required": ["user_id"]
  }
}
```

#### complete_task
```json
{
  "name": "complete_task",
  "description": "Mark a task as complete",
  "parameters": {
    "type": "object",
    "properties": {
      "user_id": {"type": "string", "description": "The user's ID"},
      "task_id": {"type": "integer", "description": "The ID of the task to complete"}
    },
    "required": ["user_id", "task_id"]
  }
}
```

#### delete_task
```json
{
  "name": "delete_task",
  "description": "Delete a task",
  "parameters": {
    "type": "object",
    "properties": {
      "user_id": {"type": "string", "description": "The user's ID"},
      "task_id": {"type": "integer", "description": "The ID of the task to delete"}
    },
    "required": ["user_id", "task_id"]
  }
}
```

#### update_task
```json
{
  "name": "update_task",
  "description": "Update a task's title or description",
  "parameters": {
    "type": "object",
    "properties": {
      "user_id": {"type": "string", "description": "The user's ID"},
      "task_id": {"type": "integer", "description": "The ID of the task to update"},
      "title": {"type": "string", "description": "New task title (optional)"},
      "description": {"type": "string", "description": "New task description (optional)"}
    },
    "required": ["user_id", "task_id"]
  }
}
```

## MCP Tools Specification

### add_task
- **Input**: user_id (string), title (string, required), description (string, optional)
- **Output**: Task object with success/error status
- **Behavior**: Creates a new task record in the database using the existing Phase 2 API

### list_tasks
- **Input**: user_id (string), status (string, optional: all/pending/completed)
- **Output**: Array of task objects filtered by user_id and status
- **Behavior**: Retrieves tasks from the database using the existing Phase 2 API

### complete_task
- **Input**: user_id (string), task_id (integer, required)
- **Output**: Updated task object with success/error status
- **Behavior**: Updates task completion status using the existing Phase 2 API

### delete_task
- **Input**: user_id (string), task_id (integer, required)
- **Output**: Success/error status
- **Behavior**: Deletes task from database using the existing Phase 2 API

### update_task
- **Input**: user_id (string), task_id (integer, required), title (string, optional), description (string, optional)
- **Output**: Updated task object with success/error status
- **Behavior**: Updates task fields using the existing Phase 2 API

## Database Additions

### conversations table
- id: integer (primary key, auto-increment)
- user_id: string (foreign key to users.id)
- created_at: timestamp
- updated_at: timestamp

### messages table
- id: integer (primary key, auto-increment)
- user_id: string (foreign key to users.id)
- conversation_id: integer (foreign key to conversations.id)
- role: string (values: "user", "assistant")
- content: text
- created_at: timestamp

## Conversation Flow

1. User sends message to POST /api/{user_id}/chat
2. System validates JWT and user_id match
3. System fetches conversation history from DB (if conversation_id provided)
4. System sends message + history to Cohere API with available tools
5. Cohere determines intent and calls appropriate tools
6. Tools execute against Phase 2 backend API
7. Cohere generates response based on tool results
8. System saves user message and assistant response to messages table
9. System returns response to user with conversation_id

## Natural Language Command Examples

### Adding Tasks
- "Add a task to buy groceries tomorrow"
- "Create a task: finish the report"
- "Remind me to call John next week"

### Listing Tasks
- "Show me my pending tasks"
- "What tasks do I have?"
- "List all my completed tasks"

### Completing Tasks
- "Complete task 3"
- "Mark my first task as done"
- "Finish the grocery task"

### Updating Tasks
- "Change task 2 to 'buy milk and bread'"
- "Update the report task to include charts"
- "Edit my first pending task"

### Deleting Tasks
- "Delete task 5"
- "Remove the meeting task"
- "Cancel my third task"

## File Structure Suggestion

### Frontend Components
- `frontend/components/ChatComponent.tsx` - Main chat interface
- `frontend/components/MessageBubble.tsx` - Individual message display
- `frontend/components/ChatInput.tsx` - Input field with send button
- `frontend/lib/chat-api.ts` - API client for chat endpoints

### Backend Endpoints
- `backend/api/chat.py` - Chat endpoint implementation
- `backend/tools/mcp_tools.py` - MCP tools implementation
- `backend/models/conversation.py` - Conversation and message models
- `backend/services/cohere_service.py` - Cohere integration service

### Database Models
- `backend/models/conversation_models.py` - SQLModel definitions for conversations/messages

## Required Dependencies

### Backend
- `cohere` - Cohere Python SDK
- `fastapi` - Web framework (already exists from Phase 2)
- `sqlmodel` - ORM (already exists from Phase 2)
- `better-auth` - Authentication (already exists from Phase 2)

### Frontend
- `react` - Component library (already exists from Phase 2)
- `next` - Framework (already exists from Phase 2)
- `tailwindcss` - Styling (already exists from Phase 2)

## Final Acceptance Checklist

- [ ] Authentication and user isolation implemented and tested
- [ ] Chat endpoint accepts messages and returns responses with conversation_id
- [ ] Cohere integration recognizes intents and calls appropriate tools
- [ ] All MCP tools (add_task, list_tasks, etc.) function correctly
- [ ] Conversation history persists in database
- [ ] Natural language commands work as specified
- [ ] Error handling provides user-friendly messages
- [ ] Cross-user data isolation verified
- [ ] Performance meets requirements (responses under 5 seconds)
- [ ] Frontend chat UI implemented and functional
- [ ] Security requirements met (JWT validation, user isolation)
- [ ] All existing Phase 2 functionality remains intact