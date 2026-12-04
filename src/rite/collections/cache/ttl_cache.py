# =============================================================================
# Docstring
# =============================================================================

"""
TTL Cache
=========

Time-To-Live (TTL) cache with automatic expiration.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections import OrderedDict
import threading
import time
from typing import Any

# =============================================================================
# Classes
# =============================================================================


class TTLCache:
    """
    TTLCache Class
    ==============

    A thread-safe cache whose entries expire after a time-to-live.

    Expiry uses ``time.monotonic``, so changes to the wall clock do not
    expire or revive entries. A stored ``None`` is a hit: use the
    ``default`` argument of :meth:`get` (or ``in``) to tell it from a
    miss. When ``max_size`` is reached, expired entries are dropped
    first, then the least recently written entry; overwriting a key that
    is already stored never evicts another key.

    Parameters
    ----------
    default_ttl : float
        Default time-to-live in seconds.
    max_size : int | None
        Optional maximum cache size.

    Example:
        >>> cache = TTLCache(default_ttl=60.0, max_size=2)
        >>> cache.put("a", None)
        >>> "a" in cache
        True
        >>> cache.get("missing", "fallback")
        'fallback'

    """

    def __init__(
        self,
        default_ttl: float = 300.0,
        max_size: int | None = None,
    ) -> None:
        """
        Initialize a TTL cache.

        Args:
            default_ttl: Default expiration time in seconds.
            max_size: Optional maximum cache size (at least 1).

        Raises:
        ------
            ValueError: If ``default_ttl`` is not positive or
                ``max_size`` is below 1.

        """
        if not default_ttl > 0:
            raise ValueError("TTL must be positive")
        if max_size is not None and max_size < 1:
            raise ValueError("max_size must be at least 1")

        self.default_ttl = default_ttl
        self.max_size = max_size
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

    def get(self, key: Any, default: Any = None) -> Any:
        """
        Get a value from cache if not expired.

        Args:
            key: The key to look up.
            default: Returned when the key is missing or expired.

        Returns:
        -------
            Any: The stored value (which may be None) or ``default``.

        """
        with self._lock:
            if not self._live(key, time.monotonic()):
                return default
            return self._cache[key][0]

    def put(self, key: Any, value: Any, ttl: float | None = None) -> None:
        """
        Add or update a key-value pair with TTL.

        Args:
            key: The key to store.
            value: The value to store.
            ttl: Optional TTL in seconds (uses default if not provided).
                Zero or less stores nothing and removes the key.

        """
        seconds = self.default_ttl if ttl is None else ttl
        with self._lock:
            self._cache.pop(key, None)
            if not seconds > 0:
                return
            now = time.monotonic()
            if self.max_size is not None and len(self._cache) >= self.max_size:
                self._clean_expired(now)
                while len(self._cache) >= self.max_size:
                    self._cache.popitem(last=False)
            self._cache[key] = (value, now + seconds)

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

    def _clean_expired(self, now: float) -> None:
        """
        Remove all expired entries.

        Args:
            now: The current monotonic time.

        """
        expired = [k for k, (_, exp) in self._cache.items() if now >= exp]
        for key in expired:
            del self._cache[key]

    def get_ttl(self, key: Any) -> float | None:
        """
        Get remaining TTL for a key.

        Args:
            key: The key to check.

        Returns:
        -------
            float | None: Remaining seconds or None if not found/expired.

        """
        with self._lock:
            now = time.monotonic()
            if not self._live(key, now):
                return None
            return self._cache[key][1] - now

    def __len__(self) -> int:
        """Return the number of unexpired items in cache."""
        with self._lock:
            self._clean_expired(time.monotonic())
            return len(self._cache)

    def __contains__(self, key: Any) -> bool:
        """Check if a non-expired key is in cache (stored None counts)."""
        with self._lock:
            return self._live(key, time.monotonic())

    def __repr__(self) -> str:
        """Return string representation."""
        return (
            f"TTLCache(default_ttl={self.default_ttl}, "
            f"size={len(self._cache)})"
        )


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "TTLCache",
]
