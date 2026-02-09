"""
Churn prediction interface.

Provides clean interface for making churn predictions with feature preprocessing.
"""

import logging
from typing import List, Tuple

import numpy as np

from src.ml.model_loader import get_model

logger = logging.getLogger(__name__)


class ChurnPredictor:
    """Churn prediction interface with feature preprocessing.
    
    Handles feature extraction, preprocessing, and prediction logic.
    """

    # Feature names in expected order for model
    FEATURE_NAMES = [
        "login_frequency",
        "feature_usage_count",
        "support_tickets",
        "last_login_days_ago",
        "account_age_days",
        "subscription_tier_encoded",
        "payment_failures",
    ]

    # Subscription tier encoding
    TIER_ENCODING = {
        "free": 0,
        "basic": 1,
        "pro": 2,
        "enterprise": 3,
    }

    def __init__(self):
        """Initialize predictor with loaded model."""
        self.model = get_model()
        logger.debug(f"ChurnPredictor initialized with model: {self.model}")

    def preprocess_features(self, user_data: dict) -> List[float]:
        """Preprocess raw user data into feature vector.
        
        Args:
            user_data: Dictionary with user metrics
            
        Returns:
            Feature vector ready for model prediction
            
        Example:
            >>> features = predictor.preprocess_features({
            ...     "login_frequency": 2.5,
            ...     "feature_usage_count": 3,
            ...     "support_tickets": 1,
            ...     "last_login_days_ago": 14,
            ...     "account_age_days": 180,
            ...     "subscription_tier": "basic",
            ...     "payment_failures": 0
            ... })
        """
        # Encode subscription tier
        tier = user_data.get("subscription_tier", "free").lower()
        tier_encoded = self.TIER_ENCODING.get(tier, 0)
        
        # Extract features in correct order
        features = [
            float(user_data.get("login_frequency", 0)),
            float(user_data.get("feature_usage_count", 0)),
            float(user_data.get("support_tickets", 0)),
            float(user_data.get("last_login_days_ago", 0)),
            float(user_data.get("account_age_days", 0)),
            float(tier_encoded),
            float(user_data.get("payment_failures", 0)),
        ]
        
        return features

    def predict(self, user_data: dict) -> Tuple[float, float]:
        """Predict churn probability for a single user.
        
        Args:
            user_data: Dictionary with user metrics
            
        Returns:
            Tuple of (churn_probability, confidence_score)
            
        Example:
            >>> churn_prob, confidence = predictor.predict({...})
            >>> print(f"Churn risk: {churn_prob:.2%}")
        """
        # Preprocess features
        features = self.preprocess_features(user_data)
        
        # Make prediction
        features_array = np.array([features])  # Model expects 2D array
        probabilities = self.model.predict_proba(features_array)
        
        # Extract churn probability (second column)
        churn_probability = float(probabilities[0][1])
        
        # Calculate confidence (distance from 0.5 threshold)
        confidence = abs(churn_probability - 0.5) * 2
        confidence = min(confidence, 1.0)
        
        logger.debug(
            f"Prediction for user {user_data.get('external_user_id')}: "
            f"churn_prob={churn_probability:.3f}, confidence={confidence:.3f}"
        )
        
        return churn_probability, confidence

    def predict_batch(self, users_data: List[dict]) -> List[Tuple[float, float]]:
        """Predict churn for multiple users.
        
        Args:
            users_data: List of user metric dictionaries
            
        Returns:
            List of (churn_probability, confidence) tuples
            
        Example:
            >>> results = predictor.predict_batch([{...}, {...}])
        """
        # Preprocess all features
        features_list = [self.preprocess_features(user) for user in users_data]
        features_array = np.array(features_list)
        
        # Batch prediction
        probabilities = self.model.predict_proba(features_array)
        
        # Extract results
        results = []
        for i, probs in enumerate(probabilities):
            churn_prob = float(probs[1])
            confidence = abs(churn_prob - 0.5) * 2
            confidence = min(confidence, 1.0)
            results.append((churn_prob, confidence))
        
        logger.info(f"Batch prediction completed for {len(users_data)} users")
        return results
