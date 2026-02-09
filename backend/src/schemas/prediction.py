"""
Churn prediction Pydantic schemas.

Request/response schemas for ML churn prediction endpoints.
"""

from enum import Enum
from typing import List

from pydantic import BaseModel, ConfigDict, Field, field_validator


class RiskLevel(str, Enum):
    """Churn risk level categorization."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class ChurnPredictionRequest(BaseModel):
    """Single user churn prediction request.
    
    Contains all features required by the ML model to predict churn.
    
    Attributes:
        external_user_id: SaaS company's user ID
        login_frequency: Average logins per week
        feature_usage_count: Number of features used
        support_tickets: Total support tickets
        last_login_days_ago: Days since last login
        account_age_days: Account age in days
        subscription_tier: Subscription level
        payment_failures: Number of payment failures
    """

    external_user_id: str = Field(..., description="SaaS company's user identifier")
    login_frequency: float = Field(..., ge=0, description="Average logins per week")
    feature_usage_count: int = Field(..., ge=0, description="Number of features used")
    support_tickets: int = Field(..., ge=0, description="Support tickets filed")
    last_login_days_ago: int = Field(..., ge=0, description="Days since last login")
    account_age_days: int = Field(..., ge=0, description="Account age in days")
    subscription_tier: str = Field(..., description="Subscription tier: free/basic/pro/enterprise")
    payment_failures: int = Field(..., ge=0, description="Payment failure count")

    @field_validator("subscription_tier")
    @classmethod
    def validate_subscription_tier(cls, v: str) -> str:
        """Validate subscription tier is one of allowed values."""
        allowed = {"free", "basic", "pro", "enterprise"}
        if v.lower() not in allowed:
            raise ValueError(f"subscription_tier must be one of: {allowed}")
        return v.lower()

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "external_user_id": "usr_abc123",
                "login_frequency": 2.5,
                "feature_usage_count": 3,
                "support_tickets": 1,
                "last_login_days_ago": 14,
                "account_age_days": 180,
                "subscription_tier": "basic",
                "payment_failures": 0,
            }
        }
    )


class ChurnPredictionResponse(BaseModel):
    """Single user churn prediction response.
    
    Attributes:
        external_user_id: SaaS company's user ID
        churn_probability: Probability of churn (0.0 to 1.0)
        risk_level: Risk categorization (low/medium/high)
        confidence: Model confidence score
    """

    external_user_id: str = Field(..., description="SaaS company's user identifier")
    churn_probability: float = Field(..., ge=0, le=1, description="Churn probability (0-1)")
    risk_level: RiskLevel = Field(..., description="Risk level: low/medium/high")
    confidence: float = Field(..., ge=0, le=1, description="Model confidence (0-1)")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "external_user_id": "usr_abc123",
                "churn_probability": 0.72,
                "risk_level": "high",
                "confidence": 0.85,
            }
        }
    )


class BatchPredictionRequest(BaseModel):
    """Batch churn prediction request.
    
    Allows predicting churn for multiple users in a single request.
    
    Attributes:
        users: List of user metrics for prediction
    """

    users: List[ChurnPredictionRequest] = Field(
        ..., min_length=1, max_length=1000, description="List of users to predict (max 1000)"
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "users": [
                    {
                        "external_user_id": "usr_abc123",
                        "login_frequency": 2.5,
                        "feature_usage_count": 3,
                        "support_tickets": 1,
                        "last_login_days_ago": 14,
                        "account_age_days": 180,
                        "subscription_tier": "basic",
                        "payment_failures": 0,
                    }
                ]
            }
        }
    )


class BatchPredictionResponse(BaseModel):
    """Batch churn prediction response.
    
    Attributes:
        predictions: List of predictions for each user
        total_processed: Total number of users processed
    """

    predictions: List[ChurnPredictionResponse] = Field(..., description="Prediction results")
    total_processed: int = Field(..., description="Total users processed")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "predictions": [
                    {
                        "external_user_id": "usr_abc123",
                        "churn_probability": 0.72,
                        "risk_level": "high",
                        "confidence": 0.85,
                    }
                ],
                "total_processed": 1,
            }
        }
    )
