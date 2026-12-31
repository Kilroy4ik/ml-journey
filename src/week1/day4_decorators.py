"""Day 4: Decorators, *args, and **kwargs."""

from collections.abc import Callable
from functools import wraps


def retry[**P, R](max_attempts: int = 3) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Retry a function up to `max_attempts` times if it raises an exception.

    If all attempts fail, re-raise the last exception.
    If `max_attempts < 1`, raise ValueError immediately.

    Real-world AI use case: retrying flaky network requests to an LLM API.
    """
    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1")

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == max_attempts - 1:
                        raise

        return wrapper

    return decorator


def require_non_empty_list[R](func: Callable[[list[float]], R]) -> Callable[[list[float]], R]:
    """Decorator for single-list numeric functions: raise ValueError if input list is empty."""

    @wraps(func)
    def wrapper(values: list[float]) -> R:
        if not values:
            raise ValueError("Input list cannot be empty")
        return func(values)

    return wrapper
