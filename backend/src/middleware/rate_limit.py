from fastapi import Request, HTTPException
from starlette.responses import JSONResponse
from collections import defaultdict
from datetime import datetime, timedelta
import time


class RateLimiter:
    def __init__(self, max_requests: int = 10, window_size: int = 60):
        self.max_requests = max_requests
        self.window_size = window_size  # in seconds
        self.requests = defaultdict(list)
    
    def is_allowed(self, identifier: str) -> bool:
        now = datetime.now()
        # Remove old requests outside the window
        self.requests[identifier] = [
            req_time for req_time in self.requests[identifier]
            if now - req_time < timedelta(seconds=self.window_size)
        ]
        
        # Check if we're under the limit
        if len(self.requests[identifier]) < self.max_requests:
            self.requests[identifier].append(now)
            return True
        
        return False


# Global rate limiter instance
rate_limiter = RateLimiter(max_requests=20, window_size=60)  # 20 requests per minute per IP


async def rate_limit_middleware(request: Request, call_next):
    # Get client IP address
    client_ip = request.client.host
    
    # Check if the request is allowed
    if not rate_limiter.is_allowed(client_ip):
        return JSONResponse(
            status_code=429,
            content={"detail": "Rate limit exceeded. Please try again later."}
        )
    
    response = await call_next(request)
    return response