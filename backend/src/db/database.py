"""
Database session management using SQLAlchemy.

Provides database engine, session factory, and dependency injection
for FastAPI routes following best practices.
"""

from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session, sessionmaker

from src.core.config import settings

# Create database engine
# pool_pre_ping=True ensures connections are valid before use
# echo=True in debug mode shows SQL queries
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=settings.DEBUG,
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Declarative base for ORM models
Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    """Dependency injection for database sessions.
    
    This function is used with FastAPI's Depends() to automatically
    manage database session lifecycle: open, use, commit/rollback, close.
    
    Yields:
        Database session
        
    Example:
        >>> @app.get("/users")
        >>> def get_users(db: Session = Depends(get_db)):
        ...     return db.query(User).all()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
