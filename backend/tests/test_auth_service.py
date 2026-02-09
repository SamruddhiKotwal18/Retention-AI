"""Tests for authentication service."""

import pytest
from fastapi import HTTPException

from src.schemas.auth import UserRegister
from src.services.auth_service import (
    authenticate_user,
    register_user,
    create_user_token,
)


class TestUserRegistration:
    """Test user registration functionality."""

    def test_register_user_success(self, test_db):
        """Test successful user registration."""
        user_data = UserRegister(
            email="newuser@example.com",
            password="SecurePass123",
            full_name="New User",
        )
        user = register_user(test_db, user_data)
        
        assert user.email == "newuser@example.com"
        assert user.full_name == "New User"
        assert user.is_active is True
        assert user.is_admin is False
        assert user.hashed_password != "SecurePass123"  # Password is hashed

    def test_register_duplicate_email(self, test_db, test_user):
        """Test registration with existing email."""
        user_data = UserRegister(
            email="test@example.com",  # Already exists
            password="SecurePass123",
            full_name="Duplicate User",
        )
        
        with pytest.raises(HTTPException) as exc_info:
            register_user(test_db, user_data)
        
        assert exc_info.value.status_code == 409


class TestUserAuthentication:
    """Test user authentication functionality."""

    def test_authenticate_valid_credentials(self, test_db, test_user):
        """Test authentication with valid credentials."""
        user = authenticate_user(test_db, "test@example.com", "TestPass123")
        
        assert user.id == test_user.id
        assert user.email == test_user.email

    def test_authenticate_invalid_email(self, test_db):
        """Test authentication with non-existent email."""
        with pytest.raises(HTTPException) as exc_info:
            authenticate_user(test_db, "nonexistent@example.com", "password")
        
        assert exc_info.value.status_code == 401

    def test_authenticate_invalid_password(self, test_db, test_user):
        """Test authentication with wrong password."""
        with pytest.raises(HTTPException) as exc_info:
            authenticate_user(test_db, "test@example.com", "WrongPassword")
        
        assert exc_info.value.status_code == 401


class TestTokenGeneration:
    """Test JWT token generation."""

    def test_create_user_token(self, test_user):
        """Test token creation for user."""
        token_response = create_user_token(test_user)
        
        assert token_response.access_token is not None
        assert token_response.token_type == "bearer"
        assert token_response.expires_in > 0
