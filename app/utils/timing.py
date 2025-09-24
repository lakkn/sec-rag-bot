"""Simple timing decorator for profiling."""

from __future__ import annotations

import time
from functools import wraps
from typing import Any, Callable, TypeVar

from app.utils.logging import get_logger

F = TypeVar("F", bound=Callable[..., Any])


def timed(name: str) -> Callable[[F], F]:
    """Decorator that logs wall time for a function call.

    Example:
        @timed("chunk_text")
        def chunk_text(...):
            ...
    """

    def decorator(func: F) -> F:
        logger = get_logger(name)

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any):  # type: ignore[override]
            start = time.time()
            try:
                return func(*args, **kwargs)
            finally:
                elapsed_ms = (time.time() - start) * 1000.0
                logger.info(f"{name} took {elapsed_ms:.1f} ms")

        return wrapper  # type: ignore[return-value]

    return decorator


