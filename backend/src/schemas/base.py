"""
Base Pydantic schemas with common patterns.

Provides reusable base classes for API responses and common utilities.
"""

from typing import Any, Dict, Optional

from pydantic import BaseModel, ConfigDict


class BaseResponse(BaseModel):
    """Standard API response wrapper.
    
    All API endpoints should return responses wrapped in this structure
    for consistency.
    
    Attributes:
        success: Whether operation succeeded
        message: Human-readable message
        data: Response payload
    """

    success: bool
    message: str
    data: Optional[Any] = None

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "success": True,
                "message": "Operation completed successfully",
                "data": {"key": "value"},
            }
        },
    )


class ErrorResponse(BaseModel):
    """Standardized error response structure.
    
    Used by exception handlers to return consistent error messages.
    
    Attributes:
        success: Always False for errors
        message: Error message
        error_code: Machine-readable error code
        details: Additional error context
    """

    success: bool = False
    message: str
    error_code: str
    details: Optional[Dict[str, Any]] = None

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "success": False,
                "message": "Invalid credentials",
                "error_code": "AUTH_INVALID_CREDENTIALS",
                "details": {"field": "email"},
            }
        }
    )


class PaginationParams(BaseModel):
    """Reusable pagination parameters.
    
    Use with FastAPI Depends() for paginated endpoints.
    
    Attributes:
        page: Current page number (1-indexed)
        page_size: Items per page
    """

    page: int = 1
    page_size: int = 50

    model_config = ConfigDict(
        json_schema_extra={"example": {"page": 1, "page_size": 50}}
    )

    @property
    def skip(self) -> int:
        """Calculate number of items to skip for current page."""
        return (self.page - 1) * self.page_size

    @property
    def limit(self) -> int:
        """Get limit for database query."""
        return self.page_size
