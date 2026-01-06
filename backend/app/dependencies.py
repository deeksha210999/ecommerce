"""
Dependency Injection
Authentication and authorization dependencies for FastAPI.
"""

from fastapi import Depends, Header
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional

from app.database import get_db
from app.models.user import User, UserRole
from app.utils.security import decode_access_token
from app.utils.exceptions import AuthenticationError, AuthorizationError


async def get_current_user(
    authorization: Optional[str] = Header(None),
    db: AsyncSession = Depends(get_db)
) -> User:
    """
    Dependency to get the current authenticated user.
    Extracts and validates JWT from Authorization header.
    
    Args:
        authorization: Bearer token from header
        db: Database session
        
    Returns:
        Current authenticated User object
        
    Raises:
        AuthenticationError: If token is missing, invalid, or expired
    """
    if not authorization:
        raise AuthenticationError("Missing authorization header")
    
    # Extract token from "Bearer <token>" format
    parts = authorization.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise AuthenticationError("Invalid authorization header format")
    
    token = parts[1]
    
    # Decode and validate token
    payload = decode_access_token(token)
    if not payload:
        raise AuthenticationError("Invalid or expired token")
    
    user_id = payload.get("user_id")
    if not user_id:
        raise AuthenticationError("Invalid token payload")
    
    # Fetch user from database
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        raise AuthenticationError("User not found")
    
    return user


async def get_current_admin(
    current_user: User = Depends(get_current_user)
) -> User:
    """
    Dependency to ensure current user is an admin.
    
    Args:
        current_user: Current authenticated user
        
    Returns:
        Current admin User object
        
    Raises:
        AuthorizationError: If user is not an admin
    """
    if current_user.role != UserRole.ADMIN:
        raise AuthorizationError("Admin access required")
    
    return current_user


async def get_current_regular_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """
    Dependency to ensure current user is a regular user.
    
    Args:
        current_user: Current authenticated user
        
    Returns:
        Current regular User object
        
    Raises:
        AuthorizationError: If user is not a regular user
    """
    if current_user.role != UserRole.USER:
        raise AuthorizationError("User access required")
    
    return current_user

