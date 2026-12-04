# =============================================================================
# Docstring
# =============================================================================

"""
Throttle Decorator
==================

Limits function execution frequency.

Examples
--------
>>> from rite.functional.decorators import decorators_throttle
>>> @decorators_throttle(1.0)
... def api_call():
...     return "response"

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable
from functools import wraps
import threading
import time
from typing import Any, TypeVar

# =============================================================================
# Types
# =============================================================================

T = TypeVar("T")

# =============================================================================
# Functions
# =============================================================================


def decorators_throttle(
    interval: float,
) -> Callable[[Callable[..., T]], Callable[..., T | None]]:
    """
    Decorator to throttle function calls (leading edge).

    The first call runs; calls within ``interval`` seconds of the last
    call that ran are skipped and return None. Time is measured with
    ``time.monotonic`` and the check is thread-safe, so concurrent
    callers cannot both pass in one interval.

    Args:
        interval: Minimum time between calls in seconds (zero or more).

    Returns:
        Decorated function with throttling.

    Raises:
        ValueError: If ``interval`` is negative or not a number.

    Examples:
        >>> @decorators_throttle(1.0)
        ... def process():
        ...     return "done"
        >>> process()  # First call executes immediately
        'done'
        >>> process() is None  # Calls within 1s are skipped
        True
    """
    if not interval >= 0:
        raise ValueError("interval must be zero or more")

    def decorator(func: Callable[..., T]) -> Callable[..., T | None]:
        lock = threading.Lock()
        last_called: float | None = None

        @wraps(func)
        def wrapped(*args: Any, **kwargs: Any) -> T | None:
            nonlocal last_called
            with lock:
                now = time.monotonic()
                if last_called is not None and now - last_called < interval:
                    return None
                last_called = now
            return func(*args, **kwargs)

        return wrapped

    return decorator


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["decorators_throttle"]
