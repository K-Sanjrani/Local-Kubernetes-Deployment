from prometheus_client import Counter, Histogram, Gauge
from typing import Dict, Any
import time


# Define metrics
mcp_tool_calls_total = Counter(
    'mcp_tool_calls_total', 
    'Total number of MCP tool calls', 
    ['tool_name', 'status']
)

mcp_tool_duration_seconds = Histogram(
    'mcp_tool_duration_seconds', 
    'Duration of MCP tool calls in seconds', 
    ['tool_name']
)

active_conversations = Gauge(
    'active_conversations', 
    'Number of active conversations'
)


class MetricsCollector:
    """Class to handle monitoring metrics for MCP tool usage."""
    
    @staticmethod
    def record_tool_call(tool_name: str, status: str = "success"):
        """Record an MCP tool call in metrics."""
        mcp_tool_calls_total.labels(tool_name=tool_name, status=status).inc()
    
    @staticmethod
    def record_tool_duration(tool_name: str, duration: float):
        """Record the duration of an MCP tool call."""
        mcp_tool_duration_seconds.labels(tool_name=tool_name).observe(duration)
    
    @staticmethod
    def set_active_conversations(count: int):
        """Set the number of active conversations."""
        active_conversations.set(count)
    
    @staticmethod
    def increment_active_conversations():
        """Increment the number of active conversations."""
        active_conversations.inc()
    
    @staticmethod
    def decrement_active_conversations():
        """Decrement the number of active conversations."""
        active_conversations.dec()