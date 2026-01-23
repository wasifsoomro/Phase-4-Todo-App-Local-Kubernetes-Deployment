# Todo AI Chatbot Development Plan

## High-Level Overview

Develop a conversational AI chatbot that enables users to manage tasks through natural language commands using Cohere API, while reusing the Phase 2 backend infrastructure and maintaining all security and user isolation requirements.

## Numbered Phases

### 1. Database Additions & Migrations
- Create SQLModel definitions for conversations and messages tables
- Add migration scripts to create the new tables in the database
- Update existing database models to include relationships with new tables
- Verify user_id foreign key constraints for proper isolation

### 2. Cohere Setup & API Key Configuration
- Install Cohere Python SDK in the backend
- Set up environment variables for Cohere API key
- Create a Cohere service wrapper for consistent API interactions
- Implement error handling for API rate limits and failures

### 3. MCP Tools Implementation
- Create stateless tools (add_task, list_tasks, complete_task, delete_task, update_task)
- Implement user_id validation in each tool to ensure security
- Connect tools to existing Phase 2 endpoints for actual task operations
- Add logging and error handling to all tools

### 4. Chat Endpoint
- Create POST /api/{user_id}/chat endpoint with JWT validation
- Implement conversation history retrieval and storage logic
- Integrate Cohere API with tool calling for intent recognition
- Format responses with conversation_id, response text, and tool_calls

### 5. Chatbot Frontend UI
- Create a chat window component with message history display
- Implement user input field with send functionality
- Add loading states and error handling for chat interactions
- Style the chat interface to match existing UI

### 6. Integration & Testing
- Connect frontend chat UI to backend chat endpoint
- Test all natural language commands with Cohere integration
- Verify user isolation and security requirements
- Conduct end-to-end testing of all chatbot functionalities

## Atomic Task List

1. [backend] Create database models for conversations and messages tables in `backend/models/conversation_models.py`
2. [backend] Add database migration scripts for new tables in `backend/migrations/`
3. [backend] Install Cohere SDK and configure API key in `backend/core/config.py`
4. [ai] Create Cohere service wrapper in `backend/services/cohere_service.py`
5. [backend] Implement add_task MCP tool in `backend/tools/mcp_tools.py`
6. [backend] Implement list_tasks MCP tool in `backend/tools/mcp_tools.py`
7. [backend] Implement complete_task MCP tool in `backend/tools/mcp_tools.py`
8. [backend] Implement delete_task MCP tool in `backend/tools/mcp_tools.py`
9. [backend] Implement update_task MCP tool in `backend/tools/mcp_tools.py`
10. [backend] Create chat endpoint POST /api/{user_id}/chat in `backend/api/chat.py`
11. [backend] Add JWT validation middleware to chat endpoint
12. [backend] Implement conversation history retrieval in chat endpoint
13. [backend] Integrate Cohere API with tool calling in chat endpoint
14. [frontend] Create ChatWindow component in `frontend/components/ChatWindow.tsx`
15. [frontend] Create MessageBubble component in `frontend/components/MessageBubble.tsx`
16. [frontend] Create ChatInput component in `frontend/components/ChatInput.tsx`
17. [frontend] Add API client functions for chat endpoint in `frontend/lib/chat-api.ts`
18. [integration] Connect frontend components to backend chat API
19. [test] Write unit tests for MCP tools in `backend/tests/test_mcp_tools.py`
20. [test] Write integration tests for chat endpoint in `backend/tests/test_chat_endpoint.py`

## Next Steps Recommendation

Start with task #1: Create database models for conversations and messages tables in `backend/models/conversation_models.py`. This establishes the foundation for conversation persistence and must be completed before implementing the tools and chat endpoint that depend on these models.