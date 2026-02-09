"""Tests for authentication API endpoints."""

import pytest


class TestRegisterEndpoint:
    """Test user registration endpoint."""

    def test_register_success(self, test_client):
        """Test successful registration."""
        response = test_client.post(
            "/api/v1/auth/register",
            json={
                "email": "newuser@example.com",
                "password": "SecurePass123",
                "full_name": "New User",
            },
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == "newuser@example.com"
        assert data["full_name"] == "New User"
        assert "hashed_password" not in data  # Should not expose password

    def test_register_duplicate_email(self, test_client, test_user):
        """Test registration with existing email."""
        response = test_client.post(
            "/api/v1/auth/register",
            json={
                "email": "test@example.com",
                "password": "SecurePass123",
            },
        )
        
        assert response.status_code == 409

    def test_register_weak_password(self, test_client):
        """Test registration with weak password."""
        response = test_client.post(
            "/api/v1/auth/register",
            json={
                "email": "user@example.com",
                "password": "weak",  # Too short
            },
        )
        
        assert response.status_code == 422  # Validation error


class TestLoginEndpoint:
    """Test user login endpoint."""

    def test_login_success(self, test_client, test_user):
        """Test successful login."""
        response = test_client.post(
            "/api/v1/auth/login",
            json={
                "email": "test@example.com",
                "password": "TestPass123",
            },
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert data["expires_in"] > 0

    def test_login_invalid_credentials(self, test_client):
        """Test login with invalid credentials."""
        response = test_client.post(
            "/api/v1/auth/login",
            json={
                "email": "test@example.com",
                "password": "WrongPassword",
            },
        )
        
        assert response.status_code == 401


class TestGetCurrentUserEndpoint:
    """Test get current user endpoint."""

    def test_get_current_user_authenticated(self, test_client, auth_headers):
        """Test getting current user with valid token."""
        response = test_client.get("/api/v1/auth/me", headers=auth_headers)
        
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == "test@example.com"
        assert "hashed_password" not in data

    def test_get_current_user_unauthenticated(self, test_client):
        """Test getting current user without token."""
        response = test_client.get("/api/v1/auth/me")
        
        assert response.status_code == 403  # Forbidden (no credentials)

    def test_get_current_user_invalid_token(self, test_client):
        """Test getting current user with invalid token."""
        response = test_client.get(
            "/api/v1/auth/me",
            headers={"Authorization": "Bearer invalid_token"},
        )
        
        assert response.status_code == 401
