from fastapi import HTTPException, Request, status
from fastapi.responses import JSONResponse
from typing import Union
import logging


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TodoException(Exception):
    """Custom exception for todo-related errors."""
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


async def todo_exception_handler(request: Request, exc: TodoException):
    """Handle custom todo exceptions."""
    logger.error(f"TodoException: {exc.message}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.message}
    )


async def http_exception_handler(request: Request, exc: HTTPException):
    """Handle HTTP exceptions."""
    logger.error(f"HTTPException: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )


async def validation_exception_handler(request: Request, exc: Exception):
    """Handle validation exceptions."""
    logger.error(f"ValidationError: {str(exc)}")
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": "Validation error", "message": str(exc)}
    )


async def general_exception_handler(request: Request, exc: Exception):
    """Handle general exceptions."""
    logger.error(f"GeneralException: {str(exc)}")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal server error", "message": "An unexpected error occurred"}
    )


def setup_error_handlers(app):
    """Register error handlers with the FastAPI app."""
    app.add_exception_handler(TodoException, todo_exception_handler)
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(Exception, general_exception_handler)
    
    # For validation errors, we'll use the default Pydantic validation error handler
    # but we can customize it if needed