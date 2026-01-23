from typing import Optional
from fastapi import HTTPException, status
from jose import JWTError, jwt
import os
from datetime import datetime
from config import SECRET_KEY, ALGORITHM


def verify_user_access(token: str, requested_user_id: str) -> bool:
    """
    Verify that the user_id in the JWT token matches the requested user_id
    """
    try:
        # Remove Bearer prefix if present
        if token.startswith("Bearer "):
            token = token[7:]

        # Decode the JWT token to get user information
        decoded_token = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        if not decoded_token:
            return False

        # Extract user_id from the token (stored as "sub")
        token_user_id = decoded_token.get("sub")

        if not token_user_id:
            return False

        # Compare the user_id in the token with the requested user_id
        return token_user_id == requested_user_id

    except JWTError:
        # Invalid token
        return False
    except Exception as e:
        # Log the exception if needed for debugging
        print(f"Error verifying user access: {str(e)}")
        return False


def get_user_id_from_token(token: str) -> Optional[str]:
    """
    Extract user_id from the JWT token
    """
    try:
        # Remove Bearer prefix if present
        if token.startswith("Bearer "):
            token = token[7:]

        # Decode the JWT token to get user information
        decoded_token = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        if not decoded_token:
            return None

        # Extract user_id from the token (stored as "sub")
        return decoded_token.get("sub")

    except JWTError:
        # Invalid token
        return None
    except Exception as e:
        # Log the exception if needed for debugging
        print(f"Error getting user_id from token: {str(e)}")
        return None


def validate_and_extract_user_id(authorization: str, expected_user_id: str) -> str:
    """
    Validate JWT token and verify user_id matches expected value
    Raises HTTPException if validation fails
    """
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization header is required"
        )

    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authorization header format. Expected 'Bearer <token>'"
        )

    token = authorization[len("Bearer "):]

    # Verify the user access
    if not verify_user_access(token, expected_user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: User ID in token does not match requested user ID"
        )

    return expected_user_id