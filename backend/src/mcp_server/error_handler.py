from typing import Union, Dict, Any
from mcp.server import Server
from mcp.types import ToolResult
import logging


logger = logging.getLogger(__name__)


class MCPErrorHandler:
    """Error handling wrapper for MCP tools."""
    
    @staticmethod
    async def handle_error(error: Exception, tool_name: str) -> ToolResult:
        """Handle errors for MCP tools and return appropriate result."""
        logger.error(f"Error in MCP tool '{tool_name}': {str(error)}")
        
        # Return a structured error result
        error_result = {
            "error": {
                "type": type(error).__name__,
                "message": str(error),
                "tool": tool_name
            }
        }
        
        return ToolResult(content=str(error_result), is_error=True)


def error_handling_wrapper(tool_func):
    """Decorator to wrap MCP tools with error handling."""
    async def wrapper(*args, **kwargs):
        try:
            return await tool_func(*args, **kwargs)
        except Exception as e:
            # Use the error handler to format the error
            return await MCPErrorHandler.handle_error(e, getattr(tool_func, '__name__', 'unknown'))
    
    return wrapper


def register_error_handlers(server: Server):
    """Register error handling for all MCP tools."""
    # This would be called when initializing the server
    pass