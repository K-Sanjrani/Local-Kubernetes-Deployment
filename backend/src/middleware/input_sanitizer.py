import re
from typing import Optional
from html import escape
import bleach


def sanitize_input(text: str) -> str:
    """
    Sanitize user input to prevent XSS and other injection attacks.
    """
    if not isinstance(text, str):
        raise ValueError("Input must be a string")
    
    # Remove potentially dangerous characters/sequences
    sanitized = text.strip()
    
    # Escape HTML characters
    sanitized = escape(sanitized)
    
    # Use bleach to strip potentially dangerous HTML tags and attributes
    # Allow only basic text formatting tags if needed, otherwise strip all
    sanitized = bleach.clean(sanitized, tags=[], strip=True)
    
    return sanitized


def validate_user_id(user_id: str) -> bool:
    """
    Validate user ID format to prevent injection attacks.
    User ID should be alphanumeric with hyphens and underscores only.
    """
    if not isinstance(user_id, str):
        return False
    
    # Allow alphanumeric characters, hyphens, and underscores only
    pattern = r'^[a-zA-Z0-9_-]+$'
    return bool(re.match(pattern, user_id))


def validate_task_title(title: str) -> bool:
    """
    Validate task title to ensure it meets requirements.
    """
    if not isinstance(title, str):
        return False
    
    # Check length
    if len(title) < 1 or len(title) > 200:
        return False
    
    # Sanitize the title
    sanitized_title = sanitize_input(title)
    
    # Check if sanitized title is different (indicating potential malicious input)
    return sanitized_title == title


def validate_task_description(description: Optional[str]) -> bool:
    """
    Validate task description if provided.
    """
    if description is None:
        return True
    
    if not isinstance(description, str):
        return False
    
    # Check length
    if len(description) > 1000:
        return False
    
    # Sanitize the description
    sanitized_description = sanitize_input(description)
    
    # Check if sanitized description is different
    return sanitized_description == description


class InputSanitizer:
    """
    A class to handle input sanitization and validation.
    """
    
    @staticmethod
    def sanitize_message_content(content: str) -> str:
        """Sanitize message content."""
        return sanitize_input(content)
    
    @staticmethod
    def validate_and_sanitize_user_id(user_id: str) -> str:
        """Validate and sanitize user ID."""
        if not validate_user_id(user_id):
            raise ValueError(f"Invalid user ID format: {user_id}")
        return sanitize_input(user_id)
    
    @staticmethod
    def validate_and_sanitize_task_title(title: str) -> str:
        """Validate and sanitize task title."""
        if not validate_task_title(title):
            raise ValueError(f"Invalid task title: {title}")
        return sanitize_input(title)
    
    @staticmethod
    def validate_and_sanitize_task_description(description: Optional[str]) -> Optional[str]:
        """Validate and sanitize task description."""
        if description is not None and not validate_task_description(description):
            raise ValueError(f"Invalid task description: {description}")
        return sanitize_input(description) if description else None