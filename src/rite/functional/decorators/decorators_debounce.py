# =============================================================================
# Docstring
# =============================================================================

"""
Debounce Decorator
==================

Run a function once calls have stopped for a quiet period.

Examples
--------
>>> from rite.functional.decorators import decorators_debounce
>>> @decorators_debounce(0.5)
... def save(text):
...     return text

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


def decorators_debounce(
    wait_time: float,
) -> Callable[[Callable[..., T]], Callable[..., None]]:
    """
    Decorator to debounce a function (trailing edge).

    Each call (re)starts a timer of ``wait_time`` seconds; the function
    runs once, on a background timer thread, with the arguments of the
    LAST call when no new call arrived during that time. The decorated
    function returns None at once. It also has:

    - ``cancel()``: drop the pending call, if any.
    - ``flush()``: run the pending call now and return its result
      (None when nothing is pending).
    - ``pending()``: whether a call is waiting.

    Exceptions raised on the timer thread go to ``threading.excepthook``.

    Args:
        wait_time: Quiet period in seconds (zero or more).

    Returns:
        Decorated function that schedules the call.

    Raises:
        ValueError: If ``wait_time`` is negative or not a number.

    Examples:
        >>> calls = []
        >>> @decorators_debounce(10.0)
        ... def record(value):
        ...     calls.append(value)
        ...     return value
        >>> record(1); record(2); record(3)
        >>> record.flush()
        3
        >>> calls
        [3]
    """
    if not wait_time >= 0:
        raise ValueError("wait_time must be zero or more")

    def decorator(func: Callable[..., T]) -> Callable[..., None]:
        lock = threading.Lock()
        state: dict[str, Any] = {"timer": None, "call": None}

        def take() -> tuple[tuple[Any, ...], dict[str, Any]] | None:
            """Detach and return the pending call (lock held by caller)."""
            timer = state["timer"]
            if timer is not None:
                timer.cancel()
            call = state["call"]
            state["timer"] = None
            state["call"] = None
            return call  # type: ignore[no-any-return]

        def fire(timer: threading.Timer) -> None:
            """Run the pending call if ``timer`` is still the current one."""
            with lock:
                if state["timer"] is not timer:
                    return
                call = take()
            if call is not None:
                func(*call[0], **call[1])

        @wraps(func)
        def wrapped(*args: Any, **kwargs: Any) -> None:
            with lock:
                take()
                timer = threading.Timer(wait_time, lambda: fire(timer))
                timer.daemon = True
                state["timer"] = timer
                state["call"] = (args, kwargs)
                timer.start()

        def cancel() -> None:
            with lock:
                take()

        def flush() -> T | None:
            with lock:
                call = take()
            if call is None:
                return None
            return func(*call[0], **call[1])

        def pending() -> bool:
            with lock:
                return state["call"] is not None

        wrapped.cancel = cancel  # type: ignore[attr-defined]
        wrapped.flush = flush  # type: ignore[attr-defined]
        wrapped.pending = pending  # type: ignore[attr-defined]
        return wrapped

    return decorator


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["decorators_debounce"]
