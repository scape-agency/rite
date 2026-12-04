# =============================================================================
# Docstring
# =============================================================================

"""
Memory Profiler
===============

Measure memory usage of function.

Examples
--------
>>> from rite.diagnostics.profiling import profiling_memory
>>> @profiling_memory()
... def memory_intensive():
...     data = [0] * 1000000

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable
from functools import wraps
import tracemalloc
from typing import Any, TypeVar

# =============================================================================
# Types
# =============================================================================

T = TypeVar("T")

# =============================================================================
# Functions
# =============================================================================


def profiling_memory(
    print_result: bool = True,
) -> Callable[[Callable[..., T]], Callable[..., T]]:
    """
    Decorator to measure the Python memory a function allocates.

    Uses :mod:`tracemalloc`: ``delta`` is the traced memory still held
    after the call (what the function kept, e.g. its return value) and
    ``peak`` the highest traced memory above the starting point during
    the call. Both are in bytes and stored on the wrapper as
    ``wrapper.last_memory = {"delta": int, "peak": int}`` after every
    call, also when the function raises.

    Tracing starts for the call and stops afterwards unless it was
    already running; while it was running, the peak is reset at the
    start of each call, which affects an outer measurement.

    Args:
        print_result: If True, print the delta and peak in MB.

    Returns:
        Decorated function that measures memory.

    Examples:
        >>> @profiling_memory(print_result=False)
        ... def create_list():
        ...     return [0] * 100_000
        >>> _ = create_list()
        >>> create_list.last_memory["delta"] > 700_000
        True

    Notes:
        Only allocations made through Python's allocator are traced;
        for the whole process see ``rite.system.process.process_rss_mb``.
    """

    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> T:
            started_here = not tracemalloc.is_tracing()
            if started_here:
                tracemalloc.start()
            tracemalloc.reset_peak()
            before, _ = tracemalloc.get_traced_memory()
            try:
                return func(*args, **kwargs)
            finally:
                after, peak = tracemalloc.get_traced_memory()
                if started_here:
                    tracemalloc.stop()
                memory = {
                    "delta": after - before,
                    "peak": max(0, peak - before),
                }
                wrapper.last_memory = memory  # type: ignore[attr-defined]
                if print_result:
                    print(
                        f"{func.__name__}: "
                        f"{memory['delta'] / 1024 / 1024:.2f} MB memory delta, "
                        f"{memory['peak'] / 1024 / 1024:.2f} MB peak"
                    )

        wrapper.last_memory = {"delta": 0, "peak": 0}  # type: ignore[attr-defined]
        return wrapper

    return decorator


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["profiling_memory"]
