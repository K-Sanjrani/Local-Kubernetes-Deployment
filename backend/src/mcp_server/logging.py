import logging
from functools import wraps
from typing import Callable, Any
from mcp.server import Server
from mcp.types import ToolResult


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def log_mcp_call(tool_name: str):
    """Decorator to add comprehensive logging to MCP tools."""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args, **kwargs):
            logger.info(f"MCP tool '{tool_name}' called with args: {args}, kwargs: {kwargs}")
            try:
                result = await func(*args, **kwargs)
                logger.info(f"MCP tool '{tool_name}' completed successfully with result: {result}")
                return result
            except Exception as e:
                logger.error(f"MCP tool '{tool_name}' failed with error: {str(e)}")
                raise
        return wrapper
    return decorator


def register_logging_handlers(server: Server):
    """Register logging handlers for all MCP tools."""
    # This would be called when initializing the server
    pass