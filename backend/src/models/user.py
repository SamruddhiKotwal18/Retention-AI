"""
User model for RetentionAI platform authentication.

This represents users OF the RetentionAI platform (admins, analysts),
NOT the SaaS company's end users (those are in SaaSUserMetrics).
"""

import uuid
from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from src.db.database import Base


class User(Base):
    """RetentionAI platform user (admin/analyst).
    
    Attributes:
        id: Unique user identifier (UUID)
        email: User email (unique, used for login)
        hashed_password: Bcrypt hashed password
        full_name: User's full name (optional)
        is_active: Account activation status
        is_admin: Admin privileges flag
        created_at: Account creation timestamp
        updated_at: Last modification timestamp
    """

    __tablename__ = "users"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True,
        doc="Unique user identifier",
    )
    
    email = Column(
        String(255),
        unique=True,
        nullable=False,
        index=True,
        doc="User email address (login credential)",
    )
    
    hashed_password = Column(
        String(255),
        nullable=False,
        doc="Bcrypt hashed password (never store plaintext)",
    )
    
    full_name = Column(
        String(255),
        nullable=True,
        doc="User's full name",
    )
    
    is_active = Column(
        Boolean,
        default=True,
        nullable=False,
        doc="Account active status (for soft deletion)",
    )
    
    is_admin = Column(
        Boolean,
        default=False,
        nullable=False,
        doc="Admin privileges (can retrain models, manage users)",
    )
    
    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
        doc="Account creation timestamp",
    )
    
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
        doc="Last update timestamp",
    )

    # Relationships
    uploaded_datasets = relationship(
        "SaaSUserMetrics",
        back_populates="uploader",
        cascade="all, delete-orphan",
        doc="Datasets uploaded by this user",
    )

    def __repr__(self) -> str:
        return f"<User(id={self.id}, email={self.email}, is_admin={self.is_admin})>"
