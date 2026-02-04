import logging
from fastapi import HTTPException, status
from typing import Dict, Any

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def log_info(message: str, extra: Dict[str, Any] = None):
    """Log an info message"""
    logger.info(message, extra=extra)

def log_error(message: str, extra: Dict[str, Any] = None):
    """Log an error message"""
    logger.error(message, extra=extra)

def log_warning(message: str, extra: Dict[str, Any] = None):
    """Log a warning message"""
    logger.warning(message, extra=extra)

def log_debug(message: str, extra: Dict[str, Any] = None):
    """Log a debug message"""
    logger.debug(message, extra=extra)

# Custom exceptions
class TodoException(HTTPException):
    def __init__(self, detail: str, status_code: int = status.HTTP_400_BAD_REQUEST):
        super().__init__(status_code=status_code, detail=detail)

class UserNotFoundException(TodoException):
    def __init__(self, detail: str = "User not found"):
        super().__init__(detail=detail, status_code=status.HTTP_404_NOT_FOUND)

class TodoNotFoundException(TodoException):
    def __init__(self, detail: str = "Todo not found"):
        super().__init__(detail=detail, status_code=status.HTTP_404_NOT_FOUND)

class UnauthorizedException(TodoException):
    def __init__(self, detail: str = "Unauthorized"):
        super().__init__(detail=detail, status_code=status.HTTP_401_UNAUTHORIZED)

class ValidationError(TodoException):
    def __init__(self, detail: str = "Validation error"):
        super().__init__(detail=detail, status_code=status.HTTP_422_UNPROCESSABLE_ENTITY)