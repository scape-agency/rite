# =============================================================================
# Docstring
# =============================================================================

"""
Function Call Counter
=====================

Count how many times a function is called.

Examples
--------
>>> from rite.diagnostics.profiling import profiling_count_calls
>>> @profiling_count_calls()
... def api_call():
...     pass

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
from typing import Any, TypeVar

# =============================================================================
# Types
# =============================================================================

T = TypeVar("T")

# =============================================================================
# Functions
# =============================================================================


def profiling_count_calls(
    print_every: int | None = None,
) -> Callable[[Callable[..., T]], Callable[..., T]]:
    """
    Decorator to count function calls.

    Args:
        print_every: Print count every N calls (None or 0 = don't print).

    Raises:
        ValueError: If ``print_every`` is negative.

    Returns:
        Decorated function with call counter.

    Examples:
        >>> @profiling_count_calls()
        ... def process():
        ...     pass
        >>> process()
        >>> process.call_count
        1
        >>> @profiling_count_calls(print_every=10)
        ... def api_request():
        ...     pass
    """
    if print_every is not None and print_every < 0:
        raise ValueError(f"print_every must be >= 0, got {print_every}")

    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        lock = threading.Lock()

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> T:
            with lock:
                wrapper.call_count += 1  # type: ignore[attr-defined]
                count: int = wrapper.call_count  # type: ignore[attr-defined]
            if print_every and count % print_every == 0:
                print(f"{func.__name__} called {count} times")
            return func(*args, **kwargs)

        wrapper.call_count = 0  # type: ignore[attr-defined]
        return wrapper

    return decorator


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["profiling_count_calls"]
