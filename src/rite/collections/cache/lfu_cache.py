# =============================================================================
# Docstring
# =============================================================================

"""
LFU Cache
=========

Least Frequently Used (LFU) cache implementation.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections import OrderedDict
import threading
from typing import Any

# =============================================================================
# Classes
# =============================================================================


class LFUCache:
    """
    LFUCache Class
    ==============

    A thread-safe Least Frequently Used (LFU) cache with fixed capacity.

    ``get`` and ``put`` are O(1): keys sit in one insertion-ordered bucket
    per use count, so the evicted key is the least frequently used one,
    and among those the least recently used. A stored ``None`` is a hit:
    pass ``default`` to :meth:`get` (or use ``in``) to tell it from a
    miss.

    Parameters
    ----------
    capacity : int
        Maximum number of items to store in cache.

    Example:
        >>> cache = LFUCache(2)
        >>> cache.put("a", 1)
        >>> cache.put("b", 2)
        >>> cache.get("a")
        1
        >>> cache.put("c", 3)
        >>> "b" in cache
        False
        >>> cache.get("b", "gone")
        'gone'

    """

    def __init__(self, capacity: int) -> None:
        """
        Initialize an LFU cache.

        Args:
            capacity: Maximum cache size.

        Raises:
        ------
            ValueError: If capacity is below 1.

        """
        if capacity < 1:
            raise ValueError("Capacity must be at least 1")

        self.capacity = capacity
        self._cache: dict[Any, Any] = {}
        self._freq: dict[Any, int] = {}
        self._buckets: dict[int, OrderedDict[Any, None]] = {}
        self._min_freq = 0
        self._lock = threading.RLock()

    def get(self, key: Any, default: Any = None) -> Any:
        """
        Get a value from cache and count the use.

        Args:
            key: The key to look up.
            default: Returned when the key is missing.

        Returns:
        -------
            Any: The stored value (which may be None) or ``default``.

        """
        with self._lock:
            if key not in self._cache:
                return default
            self._increment_freq(key)
            return self._cache[key]

    def put(self, key: Any, value: Any) -> None:
        """
        Add or update a key-value pair in cache.

        Updating a stored key counts as a use and never evicts.

        Args:
            key: The key to store.
            value: The value to store.

        """
        with self._lock:
            if key in self._cache:
                self._cache[key] = value
                self._increment_freq(key)
                return
            if self.capacity < 1:
                return
            if len(self._cache) >= self.capacity:
                self._evict()
            self._cache[key] = value
            self._freq[key] = 1
            self._buckets.setdefault(1, OrderedDict())[key] = None
            self._min_freq = 1

    def delete(self, key: Any) -> bool:
        """
        Delete a key from cache.

        Args:
            key: The key to delete.

        Returns:
        -------
            bool: True if key was deleted, False if not found.

        """
        with self._lock:
            if key not in self._cache:
                return False
            del self._cache[key]
            self._unlink(key, self._freq.pop(key))
            return True

    def clear(self) -> None:
        """Clear all items from cache."""
        with self._lock:
            self._cache.clear()
            self._freq.clear()
            self._buckets.clear()
            self._min_freq = 0

    def frequency(self, key: Any) -> int:
        """
        Return how often ``key`` was used (0 when not stored).

        Args:
            key: The key to check.

        Returns:
        -------
            int: The use count.

        """
        with self._lock:
            return self._freq.get(key, 0)

    def _unlink(self, key: Any, freq: int) -> None:
        """
        Remove ``key`` from the bucket of ``freq`` and fix the minimum.

        Args:
            key: The key to unlink.
            freq: Its current use count.

        """
        bucket = self._buckets[freq]
        del bucket[key]
        if not bucket:
            del self._buckets[freq]
            if freq == self._min_freq:
                self._min_freq = min(self._buckets, default=0)

    def _increment_freq(self, key: Any) -> None:
        """
        Increment the frequency of a key.

        Args:
            key: The key that was used.

        """
        freq = self._freq[key]
        self._freq[key] = freq + 1
        bucket = self._buckets[freq]
        del bucket[key]
        if not bucket:
            del self._buckets[freq]
            if freq == self._min_freq:
                self._min_freq = freq + 1
        self._buckets.setdefault(freq + 1, OrderedDict())[key] = None

    def _evict(self) -> None:
        """Evict the least frequently (then least recently) used item."""
        key, _ = self._buckets[self._min_freq].popitem(last=False)
        if not self._buckets[self._min_freq]:
            del self._buckets[self._min_freq]
        del self._cache[key]
        del self._freq[key]

    def __len__(self) -> int:
        """Return number of items in cache."""
        return len(self._cache)

    def __contains__(self, key: Any) -> bool:
        """Check if key is in cache (does not count as a use)."""
        return key in self._cache

    def __repr__(self) -> str:
        """Return string representation."""
        return f"LFUCache(capacity={self.capacity}, size={len(self._cache)})"


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "LFUCache",
]
