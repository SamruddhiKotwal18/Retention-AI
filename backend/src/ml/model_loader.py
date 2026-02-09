"""
ML model loader with singleton pattern.

Loads serialized scikit-learn model once at startup and caches in memory.
Falls back to mock model if no trained model exists.
"""

import logging
import os
from typing import Any, Optional

from src.core.config import settings

logger = logging.getLogger(__name__)

# Global model instance (singleton)
_model_instance: Optional[Any] = None


class MockChurnModel:
    """Mock churn model for development/testing.
    
    Returns deterministic predictions based on simple heuristics
    until a real model is trained.
    """

    def predict_proba(self, X: list) -> list:
        """Mock prediction with simple heuristics.
        
        Args:
            X: Feature matrix (list of feature lists)
            
        Returns:
            List of [no_churn_prob, churn_prob] for each sample
        """
        predictions = []
        
        for features in X:
            # Simple heuristic based on first few features
            # [login_frequency, feature_usage_count, support_tickets, last_login_days_ago, ...]
            
            login_frequency = features[0] if len(features) > 0 else 0
            last_login_days_ago = features[3] if len(features) > 3 else 0
            support_tickets = features[2] if len(features) > 2 else 0
            
            # Higher churn if low login frequency, long time since last login, many support tickets
            churn_score = 0.5  # Base score
            
            if login_frequency < 1.0:
                churn_score += 0.2
            if last_login_days_ago > 30:
                churn_score += 0.2
            if support_tickets > 3:
                churn_score += 0.1
            
            churn_score = min(churn_score, 0.95)  # Cap at 95%
            predictions.append([1 - churn_score, churn_score])
        
        return predictions

    def __repr__(self) -> str:
        return "<MockChurnModel (placeholder)>"


def load_model() -> Any:
    """Load ML model from disk or create mock model.
    
    Attempts to load serialized model from settings.MODEL_PATH.
    Falls back to mock model if file doesn't exist.
    
    Returns:
        Loaded scikit-learn model or MockChurnModel
        
    Example:
        >>> model = load_model()
        >>> predictions = model.predict_proba([[2.5, 3, 1, 14, 180, 0, 0]])
    """
    global _model_instance
    
    if _model_instance is not None:
        logger.debug("Model already loaded, returning cached instance")
        return _model_instance
    
    model_path = settings.MODEL_PATH
    
    # Try to load real model
    if os.path.exists(model_path):
        try:
            import joblib
            _model_instance = joblib.load(model_path)
            logger.info(f"ML model loaded successfully from {model_path}")
            return _model_instance
        except Exception as e:
            logger.error(f"Failed to load model from {model_path}: {e}")
            logger.warning("Falling back to mock model")
    else:
        logger.warning(f"Model file not found at {model_path}, using mock model")
    
    # Fall back to mock model
    _model_instance = MockChurnModel()
    logger.info("Using mock churn model for predictions")
    
    return _model_instance


def get_model() -> Any:
    """Get loaded model instance.
    
    Returns cached model if already loaded, otherwise loads it.
    
    Returns:
        ML model instance
    """
    if _model_instance is None:
        return load_model()
    return _model_instance


def reset_model() -> None:
    """Reset model instance (useful for testing).
    
    Forces model to be reloaded on next get_model() call.
    """
    global _model_instance
    _model_instance = None
    logger.info("Model instance reset")
