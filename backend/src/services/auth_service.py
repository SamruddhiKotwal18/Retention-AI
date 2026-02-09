"""
Authentication service layer.

Business logic for user registration, login, and token management.
Follows single responsibility principle - no direct HTTP handling.
"""

import logging
from typing import Optional

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from src.core.security import create_access_token, get_password_hash, verify_password
from src.core.config import settings
from src.models.user import User
from src.schemas.auth import TokenResponse, UserRegister

logger = logging.getLogger(__name__)


def register_user(db: Session, user_data: UserRegister) -> User:
    """Register a new user.
    
    Args:
        db: Database session
        user_data: User registration data (validated)
        
    Returns:
        Created user object
        
    Raises:
        HTTPException: 409 if email already exists
        
    Example:
        >>> user = register_user(db, UserRegister(email="test@example.com", password="Pass123"))
    """
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        logger.warning(f"Registration attempt with existing email: {user_data.email}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )
    
    # Hash password
    hashed_password = get_password_hash(user_data.password)
    
    # Create user
    db_user = User(
        email=user_data.email,
        hashed_password=hashed_password,
        full_name=user_data.full_name,
        is_active=True,
        is_admin=False,
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    logger.info(f"New user registered: {db_user.email} (ID: {db_user.id})")
    return db_user


def authenticate_user(db: Session, email: str, password: str) -> User:
    """Authenticate user with email and password.
    
    Args:
        db: Database session
        email: User email
        password: Plain text password
        
    Returns:
        Authenticated user object
        
    Raises:
        HTTPException: 401 if credentials invalid or account inactive
        
    Example:
        >>> user = authenticate_user(db, "test@example.com", "Pass123")
    """
    # Find user by email
    user = db.query(User).filter(User.email == email).first()
    
    if not user:
        logger.warning(f"Login attempt with non-existent email: {email}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Verify password
    if not verify_password(password, user.hashed_password):
        logger.warning(f"Failed login attempt for user: {email}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Check if account is active
    if not user.is_active:
        logger.warning(f"Login attempt for inactive account: {email}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Account is inactive",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    logger.info(f"User authenticated: {user.email} (ID: {user.id})")
    return user


def create_user_token(user: User) -> TokenResponse:
    """Create JWT access token for authenticated user.
    
    Args:
        user: Authenticated user object
        
    Returns:
        Token response with access token and expiry
        
    Example:
        >>> token_response = create_user_token(user)
        >>> print(token_response.access_token)
    """
    # Create token payload
    token_data = {
        "sub": user.email,
        "user_id": str(user.id),
        "is_admin": user.is_admin,
    }
    
    # Generate JWT
    access_token = create_access_token(data=token_data)
    
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,  # Convert to seconds
    )


def get_current_user(db: Session, token: str) -> User:
    """Get current user from JWT token.
    
    Args:
        db: Database session
        token: JWT access token
        
    Returns:
        Current user object
        
    Raises:
        HTTPException: 401 if token invalid or user not found
        
    Example:
        >>> user = get_current_user(db, token)
    """
    from src.core.security import decode_access_token
    
    # Decode token
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Extract user email
    user_email: str = payload.get("sub")
    if not user_email:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Fetch user from database
    user = db.query(User).filter(User.email == user_email).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Check if account is active
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Account is inactive",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user
