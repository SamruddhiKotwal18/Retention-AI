"""Pydantic schemas for request/response validation."""

from src.schemas.base import BaseResponse, ErrorResponse
from src.schemas.auth import UserRegister, UserLogin, TokenResponse, UserResponse
from src.schemas.prediction import (
    ChurnPredictionRequest,
    ChurnPredictionResponse,
    BatchPredictionRequest,
    BatchPredictionResponse,
)

__all__ = [
    "BaseResponse",
    "ErrorResponse",
    "UserRegister",
    "UserLogin",
    "TokenResponse",
    "UserResponse",
    "ChurnPredictionRequest",
    "ChurnPredictionResponse",
    "BatchPredictionRequest",
    "BatchPredictionResponse",
]
