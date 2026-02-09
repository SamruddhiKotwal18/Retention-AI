"""
Health check API routes.

Provides system health and readiness endpoints.
"""

import logging

from fastapi import APIRouter, status
from pydantic import BaseModel

from src.core.config import settings
from src.ml.model_loader import get_model

logger = logging.getLogger(__name__)

# Create router for health endpoints
router = APIRouter(tags=["Health"])


class HealthResponse(BaseModel):
    """Health check response schema."""

    status: str
    environment: str
    model_loaded: bool
    model_type: str


@router.get(
    "/health",
    response_model=HealthResponse,
    status_code=status.HTTP_200_OK,
    summary="Health check",
    description="Check service health status and readiness",
)
def health_check() -> HealthResponse:
    """System health check endpoint.
    
    Returns service status, environment, and model availability.
    Used by Docker health checks and monitoring systems.
    
    Returns:
        Health status information
    """
    # Check if model is loaded
    model = get_model()
    model_loaded = model is not None
    model_type = type(model).__name__
    
    logger.debug(f"Health check: environment={settings.ENVIRONMENT}, model={model_type}")
    
    return HealthResponse(
        status="healthy",
        environment=settings.ENVIRONMENT,
        model_loaded=model_loaded,
        model_type=model_type,
    )
