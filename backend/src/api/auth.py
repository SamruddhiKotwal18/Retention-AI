"""
Authentication API routes.

Handles user registration, login, and profile endpoints.
Part of /api/v1/auth router.
"""

import logging

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from src.db.database import get_db
from src.schemas.auth import TokenResponse, UserLogin, UserRegister, UserResponse
from src.services.auth_service import (
    authenticate_user,
    create_user_token,
    get_current_user,
    register_user,
)

logger = logging.getLogger(__name__)

# Create router for auth endpoints
router = APIRouter(prefix="/api/v1/auth", tags=["Authentication"])

# Security scheme for JWT
security = HTTPBearer()


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register new user",
    description="Create a new user account with email and password",
)
def register(user_data: UserRegister, db: Session = Depends(get_db)) -> UserResponse:
    """Register a new user account.
    
    Args:
        user_data: Registration data (email, password, full_name)
        db: Database session (injected)
        
    Returns:
        Created user profile
        
    Raises:
        409: Email already registered
        400: Validation error
    """
    user = register_user(db, user_data)
    return UserResponse.model_validate(user)


@router.post(
    "/login",
    response_model=TokenResponse,
    summary="Login user",
    description="Authenticate user and receive JWT access token",
)
def login(credentials: UserLogin, db: Session = Depends(get_db)) -> TokenResponse:
    """Login with email and password.
    
    Args:
        credentials: Email and password
        db: Database session (injected)
        
    Returns:
        JWT access token with expiry
        
    Raises:
        401: Invalid credentials or inactive account
    """
    user = authenticate_user(db, credentials.email, credentials.password)
    token_response = create_user_token(user)
    return token_response


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get current user",
    description="Retrieve profile of currently authenticated user",
)
def get_current_user_profile(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db),
) -> UserResponse:
    """Get current user profile.
    
    Requires valid JWT token in Authorization header.
    
    Args:
        credentials: JWT token from Authorization header (injected)
        db: Database session (injected)
        
    Returns:
        Current user profile
        
    Raises:
        401: Invalid or expired token
    """
    user = get_current_user(db, credentials.credentials)
    return UserResponse.model_validate(user)
