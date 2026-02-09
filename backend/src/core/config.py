"""
Application configuration using Pydantic Settings.

This module provides a single source of truth for all application configuration,
validated at startup. All settings are loaded from environment variables.
"""

from typing import List

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings validated from environment variables.
    
    All configuration is loaded from .env file or environment variables.
    Critical settings (DATABASE_URL, JWT_SECRET_KEY) must be provided.
    """

    # Database Configuration
    DATABASE_URL: str = Field(
        ...,
        description="PostgreSQL connection string",
        examples=["postgresql://user:password@localhost:5432/retentionai"],
    )

    # JWT Security
    JWT_SECRET_KEY: str = Field(
        ..., min_length=32, description="Secret key for JWT token encoding (min 32 chars)"
    )
    JWT_ALGORITHM: str = Field(default="HS256", description="JWT signing algorithm")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(
        default=15, ge=1, le=1440, description="JWT token expiry in minutes"
    )

    # Application Settings
    ENVIRONMENT: str = Field(default="development", description="Environment: development/staging/production")
    DEBUG: bool = Field(default=False, description="Enable debug mode")

    # CORS Configuration
    CORS_ORIGINS: str = Field(
        default="http://localhost:5173",
        description="Comma-separated list of allowed CORS origins",
    )

    # ML Model Configuration
    MODEL_PATH: str = Field(
        default="models/churn_model.pkl", description="Path to serialized ML model"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    @field_validator("CORS_ORIGINS")
    @classmethod
    def parse_cors_origins(cls, v: str) -> List[str]:
        """Parse comma-separated CORS origins into list."""
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",") if origin.strip()]
        return v

    @property
    def cors_origins_list(self) -> List[str]:
        """Get CORS origins as list."""
        if isinstance(self.CORS_ORIGINS, str):
            return [origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()]
        return self.CORS_ORIGINS


# Global settings instance - initialized once at startup
settings = Settings()
