"""
Authentication Service
Handles user registration and login logic.
"""

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.user import User, UserRole
from app.models.cart import Cart
from app.schemas.user import UserCreate, UserLogin, UserResponse, TokenResponse
from app.utils.security import hash_password, verify_password, create_access_token
from app.utils.exceptions import ConflictError, AuthenticationError


async def register_user(db: AsyncSession, user_data: UserCreate) -> TokenResponse:
    """
    Register a new user.
    
    Args:
        db: Database session
        user_data: User registration data
        
    Returns:
        TokenResponse with access token and user info
        
    Raises:
        ConflictError: If email already exists
    """
    # Check if email already exists
    existing = await db.execute(
        select(User).where(User.email == user_data.email)
    )
    if existing.scalar_one_or_none():
        raise ConflictError("Email already registered")
    
    # Create new user
    user = User(
        name=user_data.name,
        email=user_data.email,
        password_hash=hash_password(user_data.password),
        role=UserRole.USER  # Default role for new registrations
    )
    
    db.add(user)
    await db.commit()
    await db.refresh(user)
    
    # Create cart for the user
    cart = Cart(user_id=user.id)
    db.add(cart)
    await db.commit()
    
    # Generate JWT token
    token = create_access_token({
        "user_id": user.id,
        "role": user.role.value
    })
    
    return TokenResponse(
        access_token=token,
        user=UserResponse.model_validate(user)
    )


async def login_user(db: AsyncSession, login_data: UserLogin) -> TokenResponse:
    """
    Authenticate a user and return access token.
    
    Args:
        db: Database session
        login_data: Login credentials
        
    Returns:
        TokenResponse with access token and user info
        
    Raises:
        AuthenticationError: If credentials are invalid
    """
    # Find user by email
    result = await db.execute(
        select(User).where(User.email == login_data.email)
    )
    user = result.scalar_one_or_none()
    
    if not user:
        raise AuthenticationError("Invalid email or password")
    
    # Verify password
    if not verify_password(login_data.password, user.password_hash):
        raise AuthenticationError("Invalid email or password")
    
    # Generate JWT token
    token = create_access_token({
        "user_id": user.id,
        "role": user.role.value
    })
    
    return TokenResponse(
        access_token=token,
        user=UserResponse.model_validate(user)
    )

