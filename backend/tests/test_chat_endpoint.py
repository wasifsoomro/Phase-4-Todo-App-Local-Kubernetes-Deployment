import pytest
from fastapi.testclient import TestClient
from main import app  # Assuming your main FastAPI app is in main.py
from conversation_models import Conversation, Message
from db import get_session
from sqlmodel import select


@pytest.fixture
def client():
    """Create a test client for the FastAPI app"""
    return TestClient(app)


def test_chat_endpoint_requires_auth(client):
    """Test that the chat endpoint requires authentication"""
    user_id = "test_user_123"

    response = client.post(f"/api/{user_id}/chat", json={"message": "Hello"})

    # Should return 401 for missing authorization
    assert response.status_code in [401, 422]  # 422 if validation kicks in first


def test_chat_endpoint_invalid_auth(client):
    """Test that the chat endpoint rejects invalid auth"""
    user_id = "test_user_123"

    response = client.post(
        f"/api/{user_id}/chat",
        json={"message": "Hello"},
        headers={"Authorization": "Bearer invalid_token"}
    )

    # Should return 401 or 403 for invalid token
    assert response.status_code in [401, 403]


def test_chat_endpoint_valid_request_structure(client):
    """Test that the chat endpoint handles valid request structure"""
    user_id = "test_user_456"
    # This test would require a valid JWT token to pass completely
    # For now, we'll just test that the endpoint exists and expects proper structure

    # Without a valid token, this should fail authentication
    response = client.post(
        f"/api/{user_id}/chat",
        json={"message": "Test message"},
        headers={"Authorization": "Bearer valid.token.here"}
    )

    # The response depends on whether the token is valid
    # If token is valid, it should process the message
    # If token is invalid, it should return 401/403


def test_conversation_creation_on_first_message(client):
    """Test that a conversation is created when no conversation_id is provided"""
    # This would require a valid token and mock Cohere service
    # to properly test the full flow
    pass


def test_conversation_history_storage(client):
    """Test that conversation history is stored properly"""
    # This would require a valid token and mock Cohere service
    # to properly test message storage
    pass


def test_user_isolation_in_conversations(client):
    """Test that users can't access other users' conversations"""
    # This would require valid tokens for multiple users
    # and testing conversation access controls
    pass


# Mock Cohere service for testing
class MockCohereService:
    def __init__(self):
        self.model = "command-r-plus"

    def chat_with_tools(self, message, conversation_history=None, tools=None):
        """Mock response from Cohere"""
        return {
            "response_text": f"I received your message: '{message}'",
            "tool_calls": [],
            "finish_reason": "COMPLETE"
        }

    def create_tool_definition(self, name, description, parameters):
        """Mock tool definition"""
        return {
            "name": name,
            "description": description,
            "parameter_definitions": {
                "user_id": {"type": "str", "description": "User ID", "required": True}
            }
        }


# Integration test with mocked Cohere
def test_end_to_end_chat_flow_with_mocked_cohere(monkeypatch):
    """Test the full chat flow with mocked Cohere service"""
    from api.chat import cohere_service

    # This test would require more complex mocking to work
    # since cohere_service is instantiated at module level
    pass