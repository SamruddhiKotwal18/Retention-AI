"""
Structured logging configuration.

Configures logging with JSON formatting for production and
human-readable console logs for development.
"""

import logging
import sys
from typing import Any, Dict

from src.core.config import settings


class StructuredFormatter(logging.Formatter):
    """Custom formatter for structured logging.
    
    In production, outputs JSON. In development, outputs human-readable format.
    """

    def format(self, record: logging.LogRecord) -> str:
        """Format log record based on environment."""
        if settings.ENVIRONMENT == "production":
            return self._format_json(record)
        return self._format_console(record)

    def _format_json(self, record: logging.LogRecord) -> str:
        """Format as JSON for production."""
        import json
        
        log_data: Dict[str, Any] = {
            "timestamp": self.formatTime(record),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }
        
        # Add exception info if present
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)
        
        # Add extra fields
        if hasattr(record, "request_id"):
            log_data["request_id"] = record.request_id
        
        return json.dumps(log_data)

    def _format_console(self, record: logging.LogRecord) -> str:
        """Format for console (development)."""
        timestamp = self.formatTime(record, "%Y-%m-%d %H:%M:%S")
        level_color = self._get_level_color(record.levelname)
        reset_color = "\033[0m"
        
        msg = f"{timestamp} | {level_color}{record.levelname:8}{reset_color} | {record.name:20} | {record.getMessage()}"
        
        if record.exc_info:
            msg += "\n" + self.formatException(record.exc_info)
        
        return msg

    def _get_level_color(self, level: str) -> str:
        """Get ANSI color code for log level."""
        colors = {
            "DEBUG": "\033[36m",     # Cyan
            "INFO": "\033[32m",      # Green
            "WARNING": "\033[33m",   # Yellow
            "ERROR": "\033[31m",     # Red
            "CRITICAL": "\033[35m",  # Magenta
        }
        return colors.get(level, "\033[0m")


def setup_logging() -> None:
    """Configure application logging.
    
    Call this function at application startup to initialize logging.
    """
    # Determine log level
    log_level = logging.DEBUG if settings.DEBUG else logging.INFO
    
    # Create handler
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(StructuredFormatter())
    
    # Configure root logger
    logging.basicConfig(
        level=log_level,
        handlers=[handler],
        force=True,
    )
    
    # Set specific loggers
    logging.getLogger("uvicorn").setLevel(log_level)
    logging.getLogger("sqlalchemy.engine").setLevel(
        logging.INFO if settings.DEBUG else logging.WARNING
    )
    
    logger = logging.getLogger(__name__)
    logger.info(f"Logging configured for environment: {settings.ENVIRONMENT}")
