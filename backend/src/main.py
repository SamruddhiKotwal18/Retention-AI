"""
RetentionAI FastAPI Application.

Main application entry point with middleware, exception handlers,
and router registration.
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import text

from src.api import auth_router, health_router, prediction_router
from src.core.config import settings
from src.core.logging_config import setup_logging
from src.db.database import engine
from src.ml.model_loader import load_model

# Setup logging
setup_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager.
    
    Handles startup and shutdown events.
    
    Startup:
        - Load ML model
        - Verify database connection
        
    Shutdown:
        - Cleanup resources
    """
    # Startup
    logger.info(f"Starting RetentionAI API - Environment: {settings.ENVIRONMENT}")
    
    # Load ML model
    try:
        model = load_model()
        logger.info(f"ML model loaded: {type(model).__name__}")
    except Exception as e:
        logger.error(f"Failed to load ML model: {e}")
        raise
    
    # Verify database connection
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        logger.info("Database connection verified")
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        raise
    
    logger.info("Application startup complete")
    
    yield
    
    # Shutdown
    logger.info("Shutting down RetentionAI API")


# Create FastAPI application
app = FastAPI(
    title="RetentionAI API",
    description="SaaS Churn Analytics Platform - Predict user churn and monitor retention metrics",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)


# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Exception Handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Handle HTTP exceptions with structured JSON response.
    
    Args:
        request: FastAPI request
        exc: HTTP exception
        
    Returns:
        JSON error response
    """
    logger.warning(
        f"HTTP {exc.status_code}: {exc.detail} "
        f"[{request.method} {request.url.path}]"
    )
    
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.detail,
            "error_code": f"HTTP_{exc.status_code}",
        },
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Handle unexpected exceptions with structured JSON response.
    
    Args:
        request: FastAPI request
        exc: Generic exception
        
    Returns:
        JSON error response
    """
    logger.error(
        f"Unhandled exception: {str(exc)} "
        f"[{request.method} {request.url.path}]",
        exc_info=True,
    )
    
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "success": False,
            "message": "Internal server error",
            "error_code": "INTERNAL_SERVER_ERROR",
            "details": str(exc) if settings.DEBUG else None,
        },
    )


# Register routers
app.include_router(auth_router)
app.include_router(prediction_router)
app.include_router(health_router)


# Root endpoint
@app.get("/", tags=["Root"])
def root():
    """Root endpoint with API information.
    
    Returns:
        API welcome message
    """
    return {
        "message": "RetentionAI API",
        "version": "0.1.0",
        "docs": "/docs",
        "health": "/health",
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="debug" if settings.DEBUG else "info",
    )
