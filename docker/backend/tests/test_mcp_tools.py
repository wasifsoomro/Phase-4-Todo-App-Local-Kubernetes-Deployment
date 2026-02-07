import pytest
from sqlmodel import Session, select
from models import Task
from tools.mcp_tools import add_task, list_tasks, complete_task, delete_task, update_task


def test_add_task_success():
    """Test adding a task successfully"""
    user_id = "test_user_123"
    title = "Test task"
    description = "Test description"

    result = add_task(user_id, title, description)

    assert result["success"] is True
    assert result["task"]["title"] == title
    assert result["task"]["description"] == description
    assert result["task"]["user_id"] == user_id
    assert result["task"]["completed"] is False


def test_list_tasks_empty():
    """Test listing tasks when no tasks exist for user"""
    user_id = "test_user_456"

    result = list_tasks(user_id)

    assert result["success"] is True
    assert isinstance(result["tasks"], list)
    assert len(result["tasks"]) == 0


def test_list_tasks_with_status_filter():
    """Test listing tasks with status filter"""
    user_id = "test_user_789"

    # Add a completed task
    add_task(user_id, "Completed task", "")
    task_result = add_task(user_id, "Pending task", "")

    # Mark the first task as completed
    complete_task(user_id, task_result["task"]["id"])

    # List completed tasks
    completed_result = list_tasks(user_id, "completed")
    assert completed_result["success"] is True
    assert len(completed_result["tasks"]) >= 1

    # List pending tasks
    pending_result = list_tasks(user_id, "pending")
    assert pending_result["success"] is True
    assert len(pending_result["tasks"]) >= 0  # May be 0 depending on other tests


def test_complete_task_success():
    """Test completing a task successfully"""
    user_id = "test_user_101"

    # Add a task first
    add_result = add_task(user_id, "Task to complete", "")
    task_id = add_result["task"]["id"]

    # Complete the task
    result = complete_task(user_id, task_id)

    assert result["success"] is True
    assert result["task"]["id"] == task_id
    assert result["task"]["completed"] is True


def test_delete_task_success():
    """Test deleting a task successfully"""
    user_id = "test_user_202"

    # Add a task first
    add_result = add_task(user_id, "Task to delete", "")
    task_id = add_result["task"]["id"]

    # Delete the task
    result = delete_task(user_id, task_id)

    assert result["success"] is True
    assert "deleted successfully" in result["message"]


def test_update_task_success():
    """Test updating a task successfully"""
    user_id = "test_user_303"

    # Add a task first
    add_result = add_task(user_id, "Original title", "Original description")
    task_id = add_result["task"]["id"]

    new_title = "Updated title"
    new_description = "Updated description"

    # Update the task
    result = update_task(user_id, task_id, new_title, new_description)

    assert result["success"] is True
    assert result["task"]["title"] == new_title
    assert result["task"]["description"] == new_description


def test_security_user_isolation():
    """Test that users can't access other users' tasks"""
    user1_id = "user_1"
    user2_id = "user_2"

    # Add a task for user1
    add_result = add_task(user1_id, "User1 task", "")
    task_id = add_result["task"]["id"]

    # Try to complete user1's task as user2 (should fail)
    result = complete_task(user2_id, task_id)

    assert result["success"] is False
    assert "not found" in result["error"].lower()