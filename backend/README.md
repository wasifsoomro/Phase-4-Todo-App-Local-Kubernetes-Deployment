# Todo Backend API

This is the backend for the Todo Full-Stack Web Application Phase 3, built with FastAPI and SQLModel. Includes AI-powered chatbot functionality using Cohere for natural language task management.

## Features

- Secure JWT-based authentication
- Full CRUD operations for tasks
- User isolation (users can only access their own tasks)
- Task filtering and sorting
- PostgreSQL database integration
- AI-powered chatbot with natural language processing
- Conversation persistence and history
- MCP tools integration for task operations

## Installation

1. Clone the repository
2. Navigate to the backend directory
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set up environment variables:

Create a `.env` file with the following variables:

```env
DATABASE_URL=postgresql://username:password@localhost/dbname
BETTER_AUTH_SECRET=your-secret-key-here
COHERE_API_KEY=your-cohere-api-key-here
```

## Running the Application

To run the application in development mode:

```bash
cd backend
uvicorn main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`.

## API Endpoints

The API provides the following endpoints:

### Authentication

All endpoints require a valid JWT token in the Authorization header:

```
Authorization: Bearer <jwt-token>
```

### Task Operations

- `GET /api/{user_id}/tasks` - Get all tasks for a user
- `POST /api/{user_id}/tasks` - Create a new task
- `GET /api/{user_id}/tasks/{task_id}` - Get a specific task
- `PUT /api/{user_id}/tasks/{task_id}` - Update a task
- `DELETE /api/{user_id}/tasks/{task_id}` - Delete a task
- `PATCH /api/{user_id}/tasks/{task_id}/complete` - Toggle task completion status

### Chat Operations

- `POST /api/{user_id}/chat` - Chat with the AI assistant to manage tasks using natural language

#### Chat Request Format

```json
{
  "message": "string",
  "conversation_id": "integer (optional)"
}
```

#### Chat Response Format

```json
{
  "conversation_id": "integer",
  "response": "string",
  "tool_calls": "array of objects",
  "tool_results": "array of objects"
}
```

### Query Parameters

For the GET /tasks endpoint, you can use:

- `status`: Filter by status (all/pending/completed)
- `sort`: Sort by (created/title/due_date)

## Environment Variables

- `DATABASE_URL`: PostgreSQL database connection string
- `BETTER_AUTH_SECRET`: Secret key for JWT token verification
- `COHERE_API_KEY`: API key for Cohere AI service (required for chatbot functionality)

## Security

- All endpoints require JWT authentication
- User isolation is enforced: users can only access their own data
- User ID in the JWT token is validated against the user_id in the path
- Proper error responses for unauthorized access (401/403)
- Chatbot conversations are isolated by user_id to prevent cross-user access
- MCP tools validate user_id to ensure secure task operations
- Conversation history is stored with user isolation enforced

## Deployment

For deploying to platforms like Hugging Face Spaces or other cloud providers:

1. Set the required environment variables:
   ```env
   DATABASE_URL=your-postgresql-database-url
   BETTER_AUTH_SECRET=your-secure-secret-key
   COHERE_API_KEY=your-cohere-api-key
   FRONTEND_URL=https://your-frontend-domain.com
   ```

2. Make sure CORS settings allow your frontend domain in `main.py`

3. The application expects to run on port 8000 by default, but this can be configured

4. For Hugging Face Spaces, create a `Dockerfile` or use the Python runtime with the appropriate requirements

5. Health check endpoint is available at `/health` for container monitoring