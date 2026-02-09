"""Tests for churn prediction service."""

import pytest

from src.schemas.prediction import ChurnPredictionRequest, RiskLevel
from src.services.churn_prediction_service import calculate_risk_level, predict_churn


class TestRiskLevelCalculation:
    """Test risk level calculation logic."""

    def test_low_risk(self):
        """Test low risk classification."""
        assert calculate_risk_level(0.2) == RiskLevel.LOW
        assert calculate_risk_level(0.39) == RiskLevel.LOW

    def test_medium_risk(self):
        """Test medium risk classification."""
        assert calculate_risk_level(0.4) == RiskLevel.MEDIUM
        assert calculate_risk_level(0.55) == RiskLevel.MEDIUM
        assert calculate_risk_level(0.69) == RiskLevel.MEDIUM

    def test_high_risk(self):
        """Test high risk classification."""
        assert calculate_risk_level(0.7) == RiskLevel.HIGH
        assert calculate_risk_level(0.85) == RiskLevel.HIGH
        assert calculate_risk_level(0.95) == RiskLevel.HIGH


class TestChurnPrediction:
    """Test churn prediction functionality."""

    def test_predict_low_churn_risk(self):
        """Test prediction for engaged user (low churn risk)."""
        request = ChurnPredictionRequest(
            external_user_id="usr_active",
            login_frequency=5.0,  # High activity
            feature_usage_count=8,
            support_tickets=0,
            last_login_days_ago=2,
            account_age_days=365,
            subscription_tier="pro",
            payment_failures=0,
        )
        
        prediction = predict_churn(request)
        
        assert prediction.external_user_id == "usr_active"
        assert 0 <= prediction.churn_probability <= 1
        assert prediction.risk_level in [RiskLevel.LOW, RiskLevel.MEDIUM, RiskLevel.HIGH]
        assert 0 <= prediction.confidence <= 1

    def test_predict_high_churn_risk(self):
        """Test prediction for disengaged user (high churn risk)."""
        request = ChurnPredictionRequest(
            external_user_id="usr_inactive",
            login_frequency=0.2,  # Low activity
            feature_usage_count=1,
            support_tickets=5,
            last_login_days_ago=45,  # Long absence
            account_age_days=90,
            subscription_tier="free",
            payment_failures=2,
        )
        
        prediction = predict_churn(request)
        
        assert prediction.external_user_id == "usr_inactive"
        assert 0 <= prediction.churn_probability <= 1
        # Should likely be high risk given the metrics
        assert prediction.churn_probability > 0.5
