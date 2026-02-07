from typing import Dict, Any, Optional
from sqlmodel import Session, select
from models import Task
from db import get_session
from conversation_models import Conversation, Message
from utils.auth import verify_user_access
from fastapi import HTTPException, status
import requests
import os


def add_task(user_id: str, title: str, description: Optional[str] = None) -> Dict[str, Any]:
    """
    Add a new task for the user
    """
    try:
        # Create a new task - let SQLModel handle the defaults
        new_task = Task(
            user_id=user_id,
            title=title,
            description=description or "",
            completed=False
        )

        # Create a new database session
        from db import engine
        import logging
        logger = logging.getLogger(__name__)

        with Session(engine) as db_session:
            db_session.add(new_task)
            db_session.commit()
            db_session.refresh(new_task)

            logger.info(f"add_task: Added task {new_task.id} for user {user_id}. Title: '{new_task.title}', Description: '{new_task.description}'")

        return {
            "success": True,
            "task": {
                "id": new_task.id,
                "title": new_task.title,
                "description": new_task.description,
                "completed": new_task.completed,
                "user_id": new_task.user_id,
                "created_at": new_task.created_at.isoformat() if new_task.created_at else None,
                "updated_at": new_task.updated_at.isoformat() if new_task.updated_at else None
            }
        }
    except Exception as e:
        import logging
        logger = logging.getLogger(__name__)
        logger.error(f"add_task: Error adding task for user {user_id}: {str(e)}")
        return {
            "success": False,
            "error": str(e)
        }


def list_tasks(user_id: str, status_filter: Optional[str] = None) -> Dict[str, Any]:
    """
    List tasks for the user with optional status filter
    """
    try:
        # Create a new database session
        from db import engine

        with Session(engine) as db_session:
            # Build query based on status filter
            query = select(Task).where(Task.user_id == user_id)

            if status_filter:
                if status_filter.lower() == "pending":
                    query = query.where(Task.completed == False)
                elif status_filter.lower() == "completed":
                    query = query.where(Task.completed == True)
                # If "all" or any other value, return all tasks

            tasks = db_session.exec(query).all()

        return {
            "success": True,
            "tasks": [
                {
                    "id": task.id,
                    "title": task.title,
                    "description": task.description,
                    "completed": task.completed,
                    "created_at": task.created_at.isoformat() if task.created_at else None,
                    "updated_at": task.updated_at.isoformat() if task.updated_at else None
                } for task in tasks
            ]
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


def complete_task(user_id: str, task_id: int) -> Dict[str, Any]:
    """
    Mark a task as complete
    """
    try:
        # Create a new database session
        from db import engine
        import logging
        logger = logging.getLogger(__name__)

        with Session(engine) as db_session:
            # Find the task for the specific user
            statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
            task = db_session.exec(statement).first()

            if not task:
                logger.warning(f"complete_task: Task with id {task_id} not found for user {user_id}")
                return {
                    "success": False,
                    "error": f"Task with id {task_id} not found for user {user_id}"
                }

            logger.info(f"complete_task: Marking task {task_id} as complete for user {user_id}. Original completed={task.completed}")

            # Update task completion status
            task.completed = True

            # Update the updated_at timestamp
            from datetime import datetime
            task.updated_at = datetime.utcnow()

            db_session.add(task)
            db_session.commit()
            db_session.refresh(task)

            logger.info(f"complete_task: Completed task {task_id}. New completed={task.completed}, updated_at='{task.updated_at}'")

        return {
            "success": True,
            "task": {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed,
                "user_id": task.user_id,
                "created_at": task.created_at.isoformat() if task.created_at else None,
                "updated_at": task.updated_at.isoformat() if task.updated_at else None
            }
        }
    except Exception as e:
        import logging
        logger = logging.getLogger(__name__)
        logger.error(f"complete_task: Error completing task {task_id} for user {user_id}: {str(e)}")
        return {
            "success": False,
            "error": str(e)
        }


def delete_task(user_id: str, task_id: int) -> Dict[str, Any]:
    """
    Delete a task
    """
    try:
        # Create a new database session
        from db import engine

        with Session(engine) as db_session:
            # Find the task for the specific user
            statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
            task = db_session.exec(statement).first()

            if not task:
                return {
                    "success": False,
                    "error": f"Task with id {task_id} not found for user {user_id}"
                }

            # Delete the task
            db_session.delete(task)
            db_session.commit()

        return {
            "success": True,
            "message": f"Task with id {task_id} deleted successfully"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


def update_task(user_id: str, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Dict[str, Any]:
    """
    Update a task's title or description
    """
    try:
        # Create a new database session
        from db import engine
        import logging
        logger = logging.getLogger(__name__)

        with Session(engine) as db_session:
            # Find the task for the specific user
            statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
            task = db_session.exec(statement).first()

            if not task:
                logger.warning(f"update_task: Task with id {task_id} not found for user {user_id}")
                return {
                    "success": False,
                    "error": f"Task with id {task_id} not found for user {user_id}"
                }

            # Log the original values for debugging
            logger.info(f"update_task: Updating task {task_id} for user {user_id}. Original: title='{task.title}', description='{task.description}'")

            # Update task fields if provided
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description

            # Update the updated_at timestamp
            from datetime import datetime
            task.updated_at = datetime.utcnow()

            db_session.add(task)
            db_session.commit()
            db_session.refresh(task)

            # Log the updated values for debugging
            logger.info(f"update_task: Updated task {task_id}. New: title='{task.title}', description='{task.description}', updated_at='{task.updated_at}'")

        return {
            "success": True,
            "task": {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed,
                "user_id": task.user_id,
                "created_at": task.created_at.isoformat() if task.created_at else None,
                "updated_at": task.updated_at.isoformat() if task.updated_at else None
            }
        }
    except Exception as e:
        import logging
        logger = logging.getLogger(__name__)
        logger.error(f"update_task: Error updating task {task_id} for user {user_id}: {str(e)}")
        return {
            "success": False,
            "error": str(e)
        }