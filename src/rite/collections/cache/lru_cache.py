# =============================================================================
# Docstring
# =============================================================================

"""
LRU Cache
=========

Least Recently Used (LRU) cache implementation.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections import OrderedDict
from collections.abc import Callable
import threading
import time
from typing import Any

# =============================================================================
# Classes
# =============================================================================


class LRUCache:
    """
    LRUCache Class
    ==============

    A thread-safe Least Recently Used (LRU) cache with fixed capacity and
    optional time-to-live.

    All operations are O(1) (``OrderedDict``). A stored ``None`` is a hit:
    pass ``default`` to :meth:`get` (or use ``in``) to tell it from a
    miss. ``hits``, ``misses`` and ``evictions`` count lookups and
    capacity evictions. Expiry uses ``time.monotonic``.

    Parameters
    ----------
    capacity : int
        Maximum number of items to store in cache.
    ttl : float | None
        Default time-to-live in seconds; None keeps entries until evicted.

    Example:
        >>> cache = LRUCache(2)
        >>> cache.put("a", 1)
        >>> cache.put("b", 2)
        >>> cache.get("a")
        1
        >>> cache.put("c", 3)
        >>> cache.keys()
        ['a', 'c']
        >>> cache.get("b", "gone")
        'gone'

    """

    def __init__(self, capacity: int, ttl: float | None = None) -> None:
        """
        Initialize an LRU cache.

        Args:
            capacity: Maximum cache size.
            ttl: Default time-to-live in seconds (None: no expiry).

        Raises:
        ------
            ValueError: If capacity is below 1 or ttl is not positive.

        """
        if capacity < 1:
            raise ValueError("Capacity must be at least 1")
        if ttl is not None and not ttl > 0:
            raise ValueError("TTL must be positive")

        self.capacity = capacity
        self.ttl = ttl
        self.hits = 0
        self.misses = 0
        self.evictions = 0
        self._cache: OrderedDict[Any, tuple[Any, float]] = OrderedDict()
        self._lock = threading.RLock()

    def _live(self, key: Any, now: float) -> bool:
        """
        Return whether ``key`` is stored and unexpired; drop it if expired.

        Args:
            key: The key to check.
            now: The current monotonic time.

        Returns:
        -------
            bool: True when the key holds a live entry.

        """
        entry = self._cache.get(key)
        if entry is None:
            return False
        if now >= entry[1]:
            del self._cache[key]
            return False
        return True

    def _snapshot(self) -> list[tuple[Any, Any]]:
        """
        Return the live (key, value) pairs, least recently used first.

        Returns:
        -------
            list[tuple[Any, Any]]: Unexpired entries.

        """
        now = time.monotonic()
        with self._lock:
            return [(k, v) for k, (v, exp) in self._cache.items() if now < exp]

    def get(self, key: Any, default: Any = None) -> Any:
        """
        Get a value from cache and mark it as recently used.

        Args:
            key: The key to look up.
            default: Returned when the key is missing or expired.

        Returns:
        -------
            Any: The stored value (which may be None) or ``default``.

        """
        with self._lock:
            if not self._live(key, time.monotonic()):
                self.misses += 1
                return default
            self._cache.move_to_end(key)
            self.hits += 1
            return self._cache[key][0]

    def put(self, key: Any, value: Any, ttl: float | None = None) -> None:
        """
        Add or update a key-value pair in cache.

        Args:
            key: The key to store.
            value: The value to store.
            ttl: Time-to-live for this entry in seconds (default: the
                cache's ``ttl``). Zero or less removes the key.

        """
        seconds = self.ttl if ttl is None else ttl
        with self._lock:
            if seconds is not None and not seconds > 0:
                self._cache.pop(key, None)
                return
            expiry = (
                float("inf") if seconds is None else time.monotonic() + seconds
            )
            if key in self._cache:
                self._cache.move_to_end(key)
            self._cache[key] = (value, expiry)
            while len(self._cache) > self.capacity:
                self._cache.popitem(last=False)
                self.evictions += 1

    def get_or_set(
        self,
        key: Any,
        factory: Callable[[], Any],
        ttl: float | None = None,
    ) -> Any:
        """
        Return the cached value, or compute, store and return it.

        The factory runs under the cache lock, so concurrent callers for
        the same key compute it once.

        Args:
            key: The key to look up.
            factory: Called without arguments on a miss.
            ttl: Time-to-live for a newly stored entry.

        Returns:
        -------
            Any: The cached or newly computed value.

        """
        missing = object()
        with self._lock:
            value = self.get(key, missing)
            if value is missing:
                value = factory()
                self.put(key, value, ttl)
            return value

    def delete(self, key: Any) -> bool:
        """
        Delete a key from cache.

        Args:
            key: The key to delete.

        Returns:
        -------
            bool: True if a live key was deleted, False otherwise.

        """
        with self._lock:
            live = self._live(key, time.monotonic())
            if live:
                del self._cache[key]
            return live

    def clear(self) -> None:
        """Clear all items from cache."""
        with self._lock:
            self._cache.clear()

    def keys(self) -> list[Any]:
        """
        Get all live keys in cache.

        Returns:
        -------
            list[Any]: Keys, least recently used first.

        """
        return [key for key, _ in self._snapshot()]

    def values(self) -> list[Any]:
        """
        Get all live values in cache.

        Returns:
        -------
            list[Any]: Values, least recently used first.

        """
        return [value for _, value in self._snapshot()]

    def items(self) -> list[tuple[Any, Any]]:
        """
        Get all live key-value pairs.

        Returns:
        -------
            list[tuple[Any, Any]]: (key, value) tuples, least recent first.

        """
        return self._snapshot()

    def __len__(self) -> int:
        """Return the number of live items in cache."""
        return len(self._snapshot())

    def __contains__(self, key: Any) -> bool:
        """Check if a live key is in cache (does not count as a use)."""
        with self._lock:
            return self._live(key, time.monotonic())

    def __repr__(self) -> str:
        """Return string representation."""
        return f"LRUCache(capacity={self.capacity}, size={len(self._cache)})"


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "LRUCache",
]
