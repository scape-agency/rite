# =============================================================================
# Docstring
# =============================================================================

"""
List Chunk Iter
===============

Lazily split any iterable into chunks.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable, Iterator
from itertools import islice
from typing import TypeVar

# =============================================================================
# Type Variables
# =============================================================================

T = TypeVar("T")

# =============================================================================
# Functions
# =============================================================================


def list_chunk_iter(items: Iterable[T], size: int) -> Iterator[list[T]]:
    """
    Yield lists of up to ``size`` items from any iterable, lazily.

    Works on generators and endless iterators (unlike ``list_chunk``,
    which slices a sequence). The last chunk may be shorter. Python 3.11
    stand-in for ``itertools.batched`` (which yields tuples).

    Args:
        items: Iterable to split.
        size: Size of each chunk. Must be a positive integer.

    Yields:
        Lists of at most ``size`` items.

    Raises:
        ValueError: If ``size`` is not positive (raised on the call, not
            on the first ``next``).

    Example:
        >>> list(list_chunk_iter(range(5), 2))
        [[0, 1], [2, 3], [4]]
    """
    if isinstance(size, bool) or not isinstance(size, int) or size < 1:
        raise ValueError("Chunk size must be a positive integer")
    return _chunks(iter(items), size)


def _chunks(iterator: Iterator[T], size: int) -> Iterator[list[T]]:
    """
    Yield chunks of ``size`` from ``iterator`` until it is exhausted.

    Args:
        iterator: Source iterator.
        size: Chunk size.

    Yields:
        Lists of at most ``size`` items.
    """
    while chunk := list(islice(iterator, size)):
        yield chunk


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["list_chunk_iter"]
