"""FastAPI route handlers."""

from src.api.auth import router as auth_router
from src.api.prediction import router as prediction_router
from src.api.health import router as health_router

__all__ = ["auth_router", "prediction_router", "health_router"]
