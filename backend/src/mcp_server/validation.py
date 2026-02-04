from functools import wraps
from typing import Callable, Any
from pydantic import ValidationError
import inspect


def validate_input_schema(schema_cls):
    """Decorator to validate input schema compliance for MCP tools."""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Get the function signature to identify the request parameter
            sig = inspect.signature(func)
            bound_args = sig.bind(*args, **kwargs)
            bound_args.apply_defaults()
            
            # Find the request parameter (usually the first parameter after 'request')
            param_names = list(sig.parameters.keys())
            if len(param_names) > 1:  # Assuming the first param after 'server' is the request
                request_param_name = param_names[1] if param_names[0] in ['server'] else param_names[0]
                
                if request_param_name in bound_args.arguments:
                    request_obj = bound_args.arguments[request_param_name]
                    
                    # Validate the request object against the schema
                    try:
                        validated_request = schema_cls(**request_obj.__dict__ if hasattr(request_obj, '__dict__') else request_obj)
                        # Replace the original request with the validated one
                        bound_args.arguments[request_param_name] = validated_request
                    except ValidationError as e:
                        raise ValueError(f"Input validation failed: {e}")
            
            # Call the original function with validated arguments
            return await func(*bound_args.args, **bound_args.kwargs)
        return wrapper
    return decorator


def register_validation_decorators():
    """Register validation decorators for all MCP tools."""
    # This would be called when initializing the server
    pass