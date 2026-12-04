# =============================================================================
# Docstring
# =============================================================================

"""
Simple Memoization
==================

Cache function results based on arguments.

Examples
--------
>>> from rite.functional.memoization import memoization_memoize
>>> @memoization_memoize()
... def fibonacci(n):
...     if n <= 1:
...         return n
...     return fibonacci(n-1) + fibonacci(n-2)

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections import OrderedDict
from collections.abc import Callable
from functools import wraps
import json
import threading
from typing import Any, TypeVar

# =============================================================================
# Types
# =============================================================================

T = TypeVar("T")

# =============================================================================
# Functions
# =============================================================================


def _memo_key(args: tuple[Any, ...], kwargs: dict[str, Any]) -> Any:
    """
    Return the cache key for one call.

    Hashable arguments give a tuple key. Otherwise the arguments are
    keyed by their JSON form (``sort_keys``, ``default=str``), and if
    even that fails by their ``repr``.

    Args:
        args: Positional arguments of the call.
        kwargs: Keyword arguments of the call.

    Returns:
        Any: A hashable key.
    """
    key: Any = (args, tuple(sorted(kwargs.items())))
    try:
        hash(key)
    except TypeError:
        try:
            key = (
                "json",
                json.dumps([args, kwargs], sort_keys=True, default=str),
            )
        except (TypeError, ValueError):
            key = ("repr", repr((args, sorted(kwargs.items()))))
    return key


def memoization_memoize(
    maxsize: int | None = None,
) -> Callable[[Callable[..., T]], Callable[..., T]]:
    """
    Decorator to memoize function results.

    Caches results based on arguments. Hashable arguments are keyed
    exactly; unhashable ones (lists, dicts) by their JSON form, with
    ``str`` for values JSON cannot encode, so ``[1]`` and ``(1,)``
    share an entry once a call has any unhashable argument. Exceptions
    are not cached. The cache is thread-safe; the function itself may
    run more than once when concurrent first calls race.

    Args:
        maxsize: Maximum number of cached results; the least recently
            used result is dropped beyond it. None (default) is
            unbounded.

    Returns:
        Decorated function with caching. It has ``cache`` (the result
        mapping) and ``cache_clear()``.

    Raises:
        ValueError: If ``maxsize`` is below 1.

    Examples:
        >>> @memoization_memoize()
        ... def expensive_computation(n):
        ...     return sum(range(n))
        >>> expensive_computation(100)
        4950
        >>> expensive_computation(100)  # Returns cached result
        4950
        >>> @memoization_memoize(maxsize=2)
        ... def total(values):
        ...     return sum(values)
        >>> total([1, 2, 3])
        6
    """
    if maxsize is not None and maxsize < 1:
        raise ValueError("maxsize must be at least 1")

    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        cache: OrderedDict[Any, T] = OrderedDict()
        lock = threading.Lock()
        missing = object()

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> T:
            key = _memo_key(args, kwargs)
            with lock:
                found: Any = cache.get(key, missing)
                if found is not missing:
                    cache.move_to_end(key)
                    return found  # type: ignore[no-any-return]
            result = func(*args, **kwargs)
            with lock:
                cache[key] = result
                cache.move_to_end(key)
                if maxsize is not None and len(cache) > maxsize:
                    cache.popitem(last=False)
            return result

        def cache_clear() -> None:
            with lock:
                cache.clear()

        wrapper.cache = cache  # type: ignore[attr-defined]
        wrapper.cache_clear = cache_clear  # type: ignore[attr-defined]
        return wrapper

    return decorator


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["memoization_memoize"]
