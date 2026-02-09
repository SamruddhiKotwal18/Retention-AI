"""
Churn prediction service layer.

Business logic for making churn predictions using the ML model.
"""

import logging
from typing import List

from src.ml.predictor import ChurnPredictor
from src.schemas.prediction import (
    BatchPredictionRequest,
    BatchPredictionResponse,
    ChurnPredictionRequest,
    ChurnPredictionResponse,
    RiskLevel,
)

logger = logging.getLogger(__name__)

# Initialize predictor (loaded once)
predictor = ChurnPredictor()


def calculate_risk_level(churn_probability: float) -> RiskLevel:
    """Map churn probability to risk level category.
    
    Args:
        churn_probability: Churn probability (0.0 to 1.0)
        
    Returns:
        Risk level: low/medium/high
        
    Thresholds:
        - Low: < 0.4
        - Medium: 0.4 to 0.7
        - High: > 0.7
    """
    if churn_probability < 0.4:
        return RiskLevel.LOW
    elif churn_probability < 0.7:
        return RiskLevel.MEDIUM
    else:
        return RiskLevel.HIGH


def predict_churn(request: ChurnPredictionRequest) -> ChurnPredictionResponse:
    """Predict churn for a single user.
    
    Args:
        request: User metrics for prediction
        
    Returns:
        Churn prediction with probability and risk level
        
    Example:
        >>> prediction = predict_churn(ChurnPredictionRequest(...))
        >>> print(prediction.risk_level)
    """
    # Convert request to dict for predictor
    user_data = {
        "external_user_id": request.external_user_id,
        "login_frequency": request.login_frequency,
        "feature_usage_count": request.feature_usage_count,
        "support_tickets": request.support_tickets,
        "last_login_days_ago": request.last_login_days_ago,
        "account_age_days": request.account_age_days,
        "subscription_tier": request.subscription_tier,
        "payment_failures": request.payment_failures,
    }
    
    # Make prediction
    churn_probability, confidence = predictor.predict(user_data)
    
    # Calculate risk level
    risk_level = calculate_risk_level(churn_probability)
    
    logger.info(
        f"Churn prediction for user {request.external_user_id}: "
        f"prob={churn_probability:.3f}, risk={risk_level.value}"
    )
    
    return ChurnPredictionResponse(
        external_user_id=request.external_user_id,
        churn_probability=churn_probability,
        risk_level=risk_level,
        confidence=confidence,
    )


def predict_batch(request: BatchPredictionRequest) -> BatchPredictionResponse:
    """Predict churn for multiple users.
    
    Args:
        request: Batch prediction request with list of users
        
    Returns:
        Batch prediction response with all predictions
        
    Example:
        >>> response = predict_batch(BatchPredictionRequest(users=[...]))
        >>> print(f"Processed {response.total_processed} users")
    """
    # Convert requests to dicts
    users_data = []
    for user_request in request.users:
        user_data = {
            "external_user_id": user_request.external_user_id,
            "login_frequency": user_request.login_frequency,
            "feature_usage_count": user_request.feature_usage_count,
            "support_tickets": user_request.support_tickets,
            "last_login_days_ago": user_request.last_login_days_ago,
            "account_age_days": user_request.account_age_days,
            "subscription_tier": user_request.subscription_tier,
            "payment_failures": user_request.payment_failures,
        }
        users_data.append(user_data)
    
    # Batch prediction
    results = predictor.predict_batch(users_data)
    
    # Build response
    predictions = []
    for i, (churn_prob, confidence) in enumerate(results):
        user_request = request.users[i]
        risk_level = calculate_risk_level(churn_prob)
        
        predictions.append(
            ChurnPredictionResponse(
                external_user_id=user_request.external_user_id,
                churn_probability=churn_prob,
                risk_level=risk_level,
                confidence=confidence,
            )
        )
    
    logger.info(f"Batch prediction completed for {len(predictions)} users")
    
    return BatchPredictionResponse(
        predictions=predictions,
        total_processed=len(predictions),
    )
