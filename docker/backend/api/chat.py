import logging
from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.responses import JSONResponse
from typing import Optional, Dict, Any, List
from sqlmodel import Session, select
from datetime import datetime
import json

from db import get_session
from conversation_models import Conversation, Message
from services.cohere_service import CohereService
from utils.auth import validate_and_extract_user_id
from tools.mcp_tools import add_task, list_tasks, complete_task, delete_task, update_task

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/{user_id}", tags=["chat"])

# Initialize Cohere service
cohere_service = CohereService()


def get_conversation_history(db_session: Session, conversation_id: int) -> List[Dict[str, str]]:
    """Retrieve conversation history from the database"""
    statement = (
        select(Message)
        .where(Message.conversation_id == conversation_id)
        .order_by(Message.created_at)
    )
    messages = db_session.exec(statement).all()

    history = []
    for msg in messages:
        history.append({
            "role": msg.role,
            "content": msg.content,
            "created_at": msg.created_at.isoformat() if msg.created_at else None
        })

    return history


def store_message(db_session: Session, user_id: str, conversation_id: int, role: str, content: str) -> Message:
    """Store a message in the database"""
    message = Message(
        user_id=user_id,
        conversation_id=conversation_id,
        role=role,
        content=content
    )
    db_session.add(message)
    db_session.commit()
    db_session.refresh(message)
    return message


def execute_tool_call(tool_call: Dict[str, Any], user_id: str) -> Dict[str, Any]:
    """Execute a tool call based on the tool name and parameters"""
    # Handle both dictionary and Pydantic model formats for tool_call
    if hasattr(tool_call, 'name'):
        # If it's a Pydantic model/object, access attributes directly
        tool_name = getattr(tool_call, 'name', None)
        parameters = getattr(tool_call, 'parameters', getattr(tool_call, 'arguments', {}))
    else:
        # If it's a dictionary, use .get() method
        tool_name = tool_call.get("name")
        parameters = tool_call.get("parameters", tool_call.get("arguments", {}))

    # Add user_id to parameters for validation
    parameters["user_id"] = user_id

    logger.info(f"execute_tool_call: Executing tool '{tool_name}' for user {user_id} with parameters: {parameters}")

    try:
        if tool_name == "add_task":
            result = add_task(**parameters)
        elif tool_name == "list_tasks":
            # Map 'status' parameter to 'status_filter' for backward compatibility
            mapped_params = parameters.copy()
            if 'status' in mapped_params:
                mapped_params['status_filter'] = mapped_params.pop('status')
            result = list_tasks(**mapped_params)
        elif tool_name == "complete_task":
            result = complete_task(**parameters)
        elif tool_name == "delete_task":
            result = delete_task(**parameters)
        elif tool_name == "update_task":
            result = update_task(**parameters)
        else:
            result = {"error": f"Unknown tool: {tool_name}"}

        logger.info(f"execute_tool_call: Tool '{tool_name}' completed for user {user_id}. Success: {result.get('success', 'unknown')}. Result: {result}")
        return result
    except Exception as e:
        error_result = {"error": f"Error executing tool {tool_name}: {str(e)}"}
        logger.error(f"execute_tool_call: Error executing tool '{tool_name}' for user {user_id}: {str(e)}")
        return error_result


@router.post("/chat")
async def chat_endpoint(
    user_id: str,
    request: Request,
    db_session: Session = Depends(get_session)
):
    """
    Chat endpoint that handles natural language requests from users
    """
    logger.info(f"Received chat request for user_id: {user_id}")

    # Get authorization header
    auth_header = request.headers.get("authorization")

    # Validate user access
    validate_and_extract_user_id(auth_header, user_id)

    # Parse request body
    try:
        body = await request.json()
        message = body.get("message", "")
        conversation_id = body.get("conversation_id")  # Optional
        logger.info(f"Processing message: {message[:50]}..." if len(message) > 50 else f"Processing message: {message}")
    except Exception as e:
        logger.error(f"Error parsing request body: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid request body"
        )

    if not message:
        logger.warning(f"Empty message received for user_id: {user_id}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Message is required"
        )

    # If no conversation_id provided, create a new conversation
    if not conversation_id:
        logger.info(f"Creating new conversation for user_id: {user_id}")
        conversation = Conversation(user_id=user_id)
        db_session.add(conversation)
        db_session.commit()
        db_session.refresh(conversation)
        conversation_id = conversation.id
        logger.info(f"Created new conversation with id: {conversation_id}")
    else:
        logger.info(f"Using existing conversation id: {conversation_id} for user_id: {user_id}")
        # Verify that the conversation belongs to the user
        statement = select(Conversation).where(
            Conversation.id == conversation_id,
            Conversation.user_id == user_id
        )
        conversation = db_session.exec(statement).first()

        if not conversation:
            logger.warning(f"User {user_id} attempted to access conversation {conversation_id} which doesn't belong to them")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Conversation does not belong to the user"
            )

    # Store the user's message
    logger.info(f"Storing user message in conversation {conversation_id}")
    store_message(db_session, user_id, conversation_id, "user", message)

    # Retrieve conversation history
    logger.info(f"Retrieving conversation history for conversation {conversation_id}")
    history = get_conversation_history(db_session, conversation_id)

    # Define tools available to the AI
    logger.info("Defining tools for Cohere service")
    tools = [
        {
            "name": "add_task",
            "description": "Add a new task for the user",
            "parameter_definitions": {
                "user_id": {"type": "str", "description": "The user's ID", "required": True},
                "title": {"type": "str", "description": "The task title", "required": True},
                "description": {"type": "str", "description": "Optional task description", "required": False}
            }
        },
        {
            "name": "list_tasks",
            "description": "List tasks for the user",
            "parameter_definitions": {
                "user_id": {"type": "str", "description": "The user's ID", "required": True},
                "status": {"type": "str", "description": "Filter tasks by status (optional)", "required": False}
            }
        },
        {
            "name": "complete_task",
            "description": "Mark a task as complete",
            "parameter_definitions": {
                "user_id": {"type": "str", "description": "The user's ID", "required": True},
                "task_id": {"type": "int", "description": "The ID of the task to complete", "required": True}
            }
        },
        {
            "name": "delete_task",
            "description": "Delete a task",
            "parameter_definitions": {
                "user_id": {"type": "str", "description": "The user's ID", "required": True},
                "task_id": {"type": "int", "description": "The ID of the task to delete", "required": True}
            }
        },
        {
            "name": "update_task",
            "description": "Update a task's title or description",
            "parameter_definitions": {
                "user_id": {"type": "str", "description": "The user's ID", "required": True},
                "task_id": {"type": "int", "description": "The ID of the task to update", "required": True},
                "title": {"type": "str", "description": "New task title (optional)", "required": False},
                "description": {"type": "str", "description": "New task description (optional)", "required": False}
            }
        }
    ]

    # Call Cohere with the message and tools
    logger.info(f"Calling Cohere service for user {user_id} with message: {message}")
    try:
        response = cohere_service.chat_with_tools(
            message=message,
            conversation_history=history,
            tools=tools
        )
        logger.info(f"Cohere API call completed. Response keys: {list(response.keys())}, Response text length: {len(response.get('response_text', ''))}")
        if response.get('error'):
            logger.warning(f"Cohere service returned an error: {response['error']}")
    except Exception as e:
        logger.error(f"Cohere API call failed: {str(e)}")
        # Fallback response for tool-related queries
        if any(word in message.lower() for word in ['task', 'complete', 'add', 'delete', 'update', 'list']):
            response = {
                "response_text": "I understand you want to manage tasks. I'm having trouble connecting to the AI service right now, but normally I can help with: adding tasks, listing tasks, completing tasks, updating tasks, or deleting tasks. Please try again in a moment.",
                "tool_calls": [],
                "finish_reason": "ERROR"
            }
        else:
            response = {
                "response_text": "I'm having trouble connecting to the AI service right now. Please try again in a moment.",
                "tool_calls": [],
                "finish_reason": "ERROR"
            }

    # Execute any tool calls returned by Cohere
    tool_results = []
    if response.get("tool_calls"):
        logger.info(f"Executing {len(response.get('tool_calls', []))} tool calls")
        for i, tool_call in enumerate(response.get("tool_calls", [])):
            logger.info(f"Processing tool call {i+1}/{len(response.get('tool_calls', []))}: {tool_call}")
            result = execute_tool_call(tool_call, user_id)
            logger.info(f"Tool call {i+1} result: {result}")
            tool_results.append({
                "tool_call": tool_call,
                "result": result
            })
    else:
        logger.info("No tool calls returned by AI, checking for manual task operations in user message")

        # As a fallback, try to parse the user message for common task operations
        # This handles cases where AI doesn't properly recognize tool calls
        import re

        # Check if this looks like a task management request
        lower_message = message.lower()
        if any(keyword in lower_message for keyword in ['add task', 'create task', 'delete task', 'remove task', 'complete task', 'finish task', 'update task']):
            logger.info("Detected potential task operation in user message, attempting to parse")

            # Try to extract task ID if this is a delete/complete operation
            task_id_match = re.search(r'task\s+(\d+)', message, re.IGNORECASE)
            if task_id_match:
                task_id = int(task_id_match.group(1))

                if 'delete' in lower_message or 'remove' in lower_message:
                    logger.info(f"Manually executing delete_task for task_id {task_id}")
                    result = delete_task(task_id=task_id, user_id=user_id)
                    tool_results.append({
                        "tool_call": {"name": "delete_task", "arguments": {"task_id": task_id}},
                        "result": result
                    })
                elif 'complete' in lower_message or 'finish' in lower_message or 'done' in lower_message:
                    logger.info(f"Manually executing complete_task for task_id {task_id}")
                    result = complete_task(task_id=task_id, user_id=user_id)
                    tool_results.append({
                        "tool_call": {"name": "complete_task", "arguments": {"task_id": task_id}},
                        "result": result
                    })

            # Try to extract task info for add/update operations
            elif any(keyword in lower_message for keyword in ['add task', 'create task']):
                # Extract title after "add task" or "create task"
                # Look for patterns like "add task 'buy groceries'" or "create task buy groceries"
                title_match = re.search(r'(?:add task|create task)\s+(?:to\s+)?(?:"([^"]+)"|\'([^\']+)\'|(.+?))(?:\s+(?:with\s+description|and\s+description|description\s+is|\.|$))', message, re.IGNORECASE)

                if not title_match:
                    # Alternative pattern: just get everything after "add task"
                    title_match = re.search(r'(?:add task|create task)\s+(.+?)(?:\.|$)', message, re.IGNORECASE)

                if title_match:
                    # Get the first non-None group
                    title_groups = title_match.groups()
                    title = next((g for g in title_groups if g is not None), "").strip()

                    logger.info(f"Manually executing add_task for title: {title}")
                    result = add_task(title=title, user_id=user_id)
                    tool_results.append({
                        "tool_call": {"name": "add_task", "arguments": {"title": title}},
                        "result": result
                    })

            # Also handle update operations
            elif 'update task' in lower_message or 'change task' in lower_message:
                # Extract task ID and new information
                task_id_match = re.search(r'task\s+(\d+)', message, re.IGNORECASE)
                if task_id_match:
                    task_id = int(task_id_match.group(1))

                    # Look for new title or description
                    title_match = re.search(r'(?:to|as|with title|new title)\s+(?:"([^"]+)"|\'([^\']+)\'|(.+?))(?:\.|$)', message, re.IGNORECASE)
                    desc_match = re.search(r'(?:with\s+description|description\s+is|desc\s+is)\s+(?:"([^"]+)"|\'([^\']+)\'|(.+?))(?:\.|$)', message, re.IGNORECASE)

                    if title_match or desc_match:
                        title_groups = title_match.groups() if title_match else None
                        desc_groups = desc_match.groups() if desc_match else None

                        new_title = next((g for g in title_groups if g is not None), None) if title_groups else None
                        new_desc = next((g for g in desc_groups if g is not None), None) if desc_groups else None

                        if new_title:
                            new_title = new_title.strip()
                        if new_desc:
                            new_desc = new_desc.strip()

                        logger.info(f"Manually executing update_task for task_id {task_id} with title: {new_title}, description: {new_desc}")
                        result = update_task(task_id=task_id, user_id=user_id, title=new_title, description=new_desc)
                        tool_results.append({
                            "tool_call": {"name": "update_task", "arguments": {"task_id": task_id, "title": new_title, "description": new_desc}},
                            "result": result
                        })

    if tool_results:
        logger.info(f"Found {len(tool_results)} tool operations to execute (either AI-triggered or manual)")

    # Generate final response based on tool results
    if tool_results:
        logger.info(f"Processed {len(tool_results)} tool results")
        # Create a summary of the tool executions for the AI to incorporate
        tool_summary = ""
        for result in tool_results:
            tool_call = result['tool_call']
            # Handle both dictionary and Pydantic model formats for tool_call
            if hasattr(tool_call, 'name'):
                tool_name = getattr(tool_call, 'name', 'unknown')
            else:
                tool_name = tool_call.get("name", "unknown") if isinstance(tool_call, dict) else 'unknown'
            tool_summary += f"\nTool {tool_name} executed with result: {result['result']}"

        # If there are tool results, ask Cohere to generate a final response incorporating the results
        try:
            final_response = cohere_service.chat_with_tools(
                message=f"The following actions were taken based on your request: {tool_summary}. Please provide a user-friendly response.",
                conversation_history=history + [{"role": "assistant", "content": tool_summary}],
                tools=[]
            )
            final_text = final_response.get("response_text", response.get("response_text", ""))
        except Exception as e:
            logger.error(f"Final response generation failed: {str(e)}")
            # Fallback to original response if final response generation fails
            final_text = response.get("response_text", f"I processed your request but am unable to generate a detailed response at this time. The action was completed: {tool_summary}")
    else:
        final_text = response.get("response_text", "I processed your request, but I don't have a specific response.")

    # Store the assistant's response
    logger.info(f"Storing assistant response in conversation {conversation_id}")
    store_message(db_session, user_id, conversation_id, "assistant", final_text)
    logger.info(f"Chat request for user {user_id} completed successfully")

    # Return response
    return {
        "conversation_id": conversation_id,
        "response": final_text,
        "tool_calls": response.get("tool_calls", []),
        "tool_results": tool_results
    }