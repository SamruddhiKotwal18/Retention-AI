"""
Churn prediction API routes.

Handles churn prediction endpoints (single and batch).
Part of /api/v1/predict router.
"""

import logging

from fastapi import APIRouter, Depends, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from src.db.database import get_db
from src.schemas.prediction import (
    BatchPredictionRequest,
    BatchPredictionResponse,
    ChurnPredictionRequest,
    ChurnPredictionResponse,
)
from src.services.auth_service import get_current_user
from src.services.churn_prediction_service import predict_batch, predict_churn

logger = logging.getLogger(__name__)

# Create router for prediction endpoints
router = APIRouter(prefix="/api/v1/predict", tags=["Churn Prediction"])

# Security scheme for JWT
security = HTTPBearer()


async def get_authenticated_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db),
):
    """Dependency to verify authentication for prediction endpoints.
    
    Args:
        credentials: JWT token (injected)
        db: Database session (injected)
        
    Returns:
        Authenticated user
        
    Raises:
        401: Invalid or expired token
    """
    return get_current_user(db, credentials.credentials)


@router.post(
    "/churn",
    response_model=ChurnPredictionResponse,
    status_code=status.HTTP_200_OK,
    summary="Predict churn for single user",
    description="Predict churn probability for a single SaaS user based on engagement metrics",
    dependencies=[Depends(get_authenticated_user)],
)
def predict_single_churn(request: ChurnPredictionRequest) -> ChurnPredictionResponse:
    """Predict churn for a single user.
    
    Requires authentication. Analyzes user engagement metrics to predict
    churn probability and risk level.
    
    Args:
        request: User metrics for prediction
        
    Returns:
        Churn prediction with probability and risk level
        
    Example:
        ```json
        {
          "external_user_id": "usr_123",
          "login_frequency": 2.5,
          "feature_usage_count": 3,
          "support_tickets": 1,
          "last_login_days_ago": 14,
          "account_age_days": 180,
          "subscription_tier": "basic",
          "payment_failures": 0
        }
        ```
    """
    logger.info(f"Churn prediction request for user: {request.external_user_id}")
    prediction = predict_churn(request)
    return prediction


@router.post(
    "/churn/batch",
    response_model=BatchPredictionResponse,
    status_code=status.HTTP_200_OK,
    summary="Predict churn for multiple users",
    description="Batch predict churn probability for up to 1000 users",
    dependencies=[Depends(get_authenticated_user)],
)
def predict_batch_churn(request: BatchPredictionRequest) -> BatchPredictionResponse:
    """Predict churn for multiple users in batch.
    
    Requires authentication. Processes up to 1000 users in a single request
    for efficient bulk predictions.
    
    Args:
        request: List of user metrics for prediction
        
    Returns:
        Batch prediction response with all predictions and count
        
    Example:
        ```json
        {
          "users": [
            {
              "external_user_id": "usr_123",
              "login_frequency": 2.5,
              ...
            },
            {
              "external_user_id": "usr_456",
              "login_frequency": 5.0,
              ...
            }
          ]
        }
        ```
    """
    logger.info(f"Batch churn prediction request for {len(request.users)} users")
    response = predict_batch(request)
    return response
