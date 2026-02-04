from typing import Any, Optional
import asyncio
from functools import wraps


class SimpleCache:
    """
    A simple in-memory cache implementation.
    In production, consider using Redis or another distributed cache.
    """
    def __init__(self):
        self._cache = {}
        self._expirations = {}
    
    def set(self, key: str, value: Any, ttl: int = 300) -> None:
        """
        Set a value in the cache with an optional TTL (time-to-live) in seconds.
        """
        self._cache[key] = value
        self._expirations[key] = asyncio.get_event_loop().time() + ttl
    
    def get(self, key: str) -> Optional[Any]:
        """
        Get a value from the cache, returning None if it doesn't exist or has expired.
        """
        if key in self._expirations:
            if asyncio.get_event_loop().time() > self._expirations[key]:
                # Entry has expired, remove it
                del self._cache[key]
                del self._expirations[key]
                return None
            return self._cache.get(key)
        return None
    
    def delete(self, key: str) -> bool:
        """
        Delete a key from the cache.
        """
        if key in self._cache:
            del self._cache[key]
            if key in self._expirations:
                del self._expirations[key]
            return True
        return False
    
    def clear(self) -> None:
        """
        Clear all entries from the cache.
        """
        self._cache.clear()
        self._expirations.clear()


# Global cache instance
cache = SimpleCache()


def cached(ttl: int = 300):
    """
    Decorator to cache function results.
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Create a cache key based on function name and arguments
            key_parts = [func.__name__]
            key_parts.extend(str(arg) for arg in args)
            key_parts.extend(f"{k}:{v}" for k, v in sorted(kwargs.items()))
            key = "|".join(key_parts)
            
            # Try to get from cache
            cached_result = cache.get(key)
            if cached_result is not None:
                return cached_result
            
            # Execute the function and cache the result
            result = await func(*args, **kwargs)
            cache.set(key, result, ttl)
            return result
        
        return wrapper
    return decorator