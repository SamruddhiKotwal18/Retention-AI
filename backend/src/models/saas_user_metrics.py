"""
SaaS User Metrics model for ML training and prediction.

This represents the SaaS company's END USERS and their engagement metrics,
NOT the RetentionAI platform users. Used for churn prediction.
"""

import uuid
from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from src.db.database import Base


class SaaSUserMetrics(Base):
    """SaaS user engagement metrics for churn prediction.
    
    Each record represents a SaaS company's user and their engagement metrics.
    This data is used for training the ML model and making churn predictions.
    
    Attributes:
        id: Unique record identifier (UUID)
        uploaded_by: RetentionAI user who uploaded this data
        external_user_id: The SaaS company's user identifier
        login_frequency: Average logins per week
        feature_usage_count: Number of features actively used
        support_tickets: Number of support tickets filed
        last_login_days_ago: Days since last login
        account_age_days: Age of account in days
        subscription_tier: Subscription level (free/basic/pro/enterprise)
        payment_failures: Number of failed payment attempts
        churned: Target variable (True if user churned)
        created_at: Record creation timestamp
        updated_at: Last modification timestamp
    """

    __tablename__ = "saas_user_metrics"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True,
        doc="Unique record identifier",
    )
    
    uploaded_by = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        doc="RetentionAI user who uploaded this dataset",
    )
    
    external_user_id = Column(
        String(255),
        nullable=False,
        index=True,
        doc="SaaS company's user identifier",
    )
    
    # Engagement Metrics (Features for ML Model)
    login_frequency = Column(
        Float,
        nullable=False,
        doc="Average logins per week",
    )
    
    feature_usage_count = Column(
        Integer,
        nullable=False,
        default=0,
        doc="Number of distinct features used",
    )
    
    support_tickets = Column(
        Integer,
        nullable=False,
        default=0,
        doc="Total support tickets filed",
    )
    
    last_login_days_ago = Column(
        Integer,
        nullable=False,
        doc="Days since last login",
    )
    
    account_age_days = Column(
        Integer,
        nullable=False,
        doc="Account age in days",
    )
    
    subscription_tier = Column(
        String(50),
        nullable=False,
        doc="Subscription level: free, basic, pro, enterprise",
    )
    
    payment_failures = Column(
        Integer,
        nullable=False,
        default=0,
        doc="Number of payment failures",
    )
    
    # Target Variable
    churned = Column(
        Boolean,
        nullable=False,
        doc="Whether user has churned (target variable)",
    )
    
    # Timestamps
    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
        doc="Record creation timestamp",
    )
    
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
        doc="Last update timestamp",
    )

    # Relationships
    uploader = relationship(
        "User",
        back_populates="uploaded_datasets",
        doc="RetentionAI user who uploaded this data",
    )

    def __repr__(self) -> str:
        return (
            f"<SaaSUserMetrics(id={self.id}, external_user_id={self.external_user_id}, "
            f"churned={self.churned})>"
        )
