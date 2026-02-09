"""
Authentication Pydantic schemas.

Request/response schemas for user registration, login, and profile.
"""

import re
import uuid
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class UserRegister(BaseModel):
    """User registration request schema.
    
    Validates email format and password strength.
    
    Attributes:
        email: Valid email address
        password: Password (min 8 chars, requires letter and number)
        full_name: Optional full name
    """

    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., min_length=8, description="Password (min 8 chars)")
    full_name: Optional[str] = Field(None, max_length=255, description="Full name")

    @field_validator("password")
    @classmethod
    def validate_password_strength(cls, v: str) -> str:
        """Validate password complexity.
        
        Requirements:
        - At least 8 characters
        - At least one letter
        - At least one number
        """
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters")
        
        if not re.search(r"[a-zA-Z]", v):
            raise ValueError("Password must contain at least one letter")
        
        if not re.search(r"\d", v):
            raise ValueError("Password must contain at least one number")
        
        return v

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "email": "user@example.com",
                "password": "SecurePass123",
                "full_name": "John Doe",
            }
        }
    )


class UserLogin(BaseModel):
    """User login request schema.
    
    Attributes:
        email: User email
        password: User password
    """

    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., description="User password")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {"email": "user@example.com", "password": "SecurePass123"}
        }
    )


class TokenResponse(BaseModel):
    """JWT token response schema.
    
    Returned after successful login.
    
    Attributes:
        access_token: JWT access token
        token_type: Token type (always "bearer")
        expires_in: Token expiry in seconds
    """

    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type")
    expires_in: int = Field(..., description="Token expiry in seconds")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer",
                "expires_in": 900,
            }
        }
    )


class UserResponse(BaseModel):
    """User profile response schema.
    
    Returned for user profile queries (excludes password).
    
    Attributes:
        id: User UUID
        email: User email
        full_name: Full name
        is_active: Account active status
        is_admin: Admin privileges
    """

    id: uuid.UUID = Field(..., description="User unique identifier")
    email: str = Field(..., description="User email address")
    full_name: Optional[str] = Field(None, description="Full name")
    is_active: bool = Field(..., description="Account active status")
    is_admin: bool = Field(..., description="Admin privileges")

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "email": "user@example.com",
                "full_name": "John Doe",
                "is_active": True,
                "is_admin": False,
            }
        },
    )
