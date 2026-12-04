# =============================================================================
# Docstring
# =============================================================================

"""
Bounded Buffer
==============

A thread-safe bounded buffer that blocks or raises errors when capacity limits
are reached.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections import deque
from collections.abc import Iterable, Iterator
import threading
from typing import Any

# =============================================================================
# Classes
# =============================================================================


class BoundedBuffer:
    """
    BoundedBuffer Class
    ===================

    A thread-safe, size-limited buffer with configurable overflow
    behaviour.

    Parameters
    ----------
    maxsize : int
        Maximum number of elements the buffer can hold.
    overflow_strategy : str
        Strategy when full:

        - ``'drop_oldest'`` (default): drop the oldest item.
        - ``'drop_newest'``: refuse the new item (``append`` returns
          False).
        - ``'raise'``: raise ``OverflowError``.
        - ``'block'``: wait until :meth:`pop` (or :meth:`clear`) makes
          room, or until ``timeout`` passes (``append`` returns False).

    Example:
        >>> buffer = BoundedBuffer(2, overflow_strategy="drop_newest")
        >>> buffer.append(1), buffer.append(2), buffer.append(3)
        (True, True, False)
        >>> buffer.pop()
        1

    """

    def __init__(
        self,
        maxsize: int,
        overflow_strategy: str = "drop_oldest",
    ) -> None:
        """
        Initialize the bounded buffer.

        Args:
            maxsize: Maximum capacity of the buffer.
            overflow_strategy: Behavior when buffer is full.

        Raises:
        ------
            ValueError: If maxsize is below 1 or the strategy is unknown.

        """
        if maxsize < 1:
            raise ValueError("maxsize must be at least 1")

        valid_strategies = {"block", "drop_oldest", "drop_newest", "raise"}
        if overflow_strategy not in valid_strategies:
            raise ValueError("Invalid overflow_strategy")

        self._capacity = maxsize
        self.maxsize = maxsize
        self.overflow_strategy = overflow_strategy
        self._buffer: deque[Any] = deque()
        self._not_full = threading.Condition(threading.Lock())

    @property
    def capacity(self) -> int:
        """Return the maximum capacity."""
        return self._capacity

    def append(self, item: Any, timeout: float | None = None) -> bool:
        """
        Add an item to the buffer.

        Args:
            item: The item to add.
            timeout: Only for ``'block'``: seconds to wait for room
                (None waits forever).

        Returns:
        -------
            bool: True if item was added, False if refused or timed out.

        Raises:
        ------
            OverflowError: If overflow_strategy is 'raise' and the buffer
                is full.

        """
        with self._not_full:
            if len(self._buffer) >= self.maxsize:
                if self.overflow_strategy == "raise":
                    raise OverflowError("Buffer is full")
                if self.overflow_strategy == "drop_newest":
                    return False
                if self.overflow_strategy == "drop_oldest":
                    self._buffer.popleft()
                elif not self._not_full.wait_for(
                    lambda: len(self._buffer) < self.maxsize, timeout
                ):
                    return False
            self._buffer.append(item)
            return True

    def extend(self, items: Iterable[Any]) -> None:
        """
        Add multiple items to the buffer, one ``append`` each.

        Args:
            items: Items to add.

        """
        for item in items:
            self.append(item)

    def pop(self) -> Any | None:
        """
        Remove and return the oldest item (None when empty).

        Wakes one writer blocked by the ``'block'`` strategy.

        Returns:
        -------
            Any | None: The oldest item or None.

        """
        with self._not_full:
            if not self._buffer:
                return None
            item = self._buffer.popleft()
            self._not_full.notify()
            return item

    def peek(self) -> Any | None:
        """
        Return the oldest item without removing it.

        Returns:
        -------
            Any | None: The oldest item or None if empty.

        """
        with self._not_full:
            return self._buffer[0] if self._buffer else None

    def get(self, index: int) -> Any | None:
        """
        Get item at index (0 is the oldest).

        Args:
            index: Position in the buffer.

        Returns:
        -------
            Any | None: The item or None if out of range.

        """
        with self._not_full:
            if 0 <= index < len(self._buffer):
                return self._buffer[index]
            return None

    def get_all(self) -> list[Any]:
        """
        Get all items in the buffer.

        Returns:
        -------
            list[Any]: All items in order (oldest first).

        """
        with self._not_full:
            return list(self._buffer)

    def clear(self) -> None:
        """Remove all items and wake every blocked writer."""
        with self._not_full:
            self._buffer.clear()
            self._not_full.notify_all()

    def is_full(self) -> bool:
        """Check if buffer is at capacity."""
        return len(self._buffer) >= self.maxsize

    def is_empty(self) -> bool:
        """Check if buffer is empty."""
        return len(self._buffer) == 0

    def __len__(self) -> int:
        """Return current number of items."""
        return len(self._buffer)

    def __iter__(self) -> Iterator[Any]:
        """Iterate over a snapshot of the items."""
        return iter(self.get_all())

    def __repr__(self) -> str:
        """Return string representation."""
        return (
            f"BoundedBuffer(capacity={self.capacity}, "
            f"size={len(self._buffer)}, "
            f"strategy={self.overflow_strategy})"
        )


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "BoundedBuffer",
]
