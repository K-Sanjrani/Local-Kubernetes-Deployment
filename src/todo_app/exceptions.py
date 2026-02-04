"""
Custom exceptions for the Todo Console Application.
"""


class TaskNotFoundError(Exception):
    """Raised when a task with a specific ID is not found."""
    pass


class InvalidTaskDescriptionError(Exception):
    """Raised when a task description is invalid (empty or contains only whitespace)."""
    pass


class InvalidTaskIdError(Exception):
    """Raised when a task ID is invalid."""
    pass