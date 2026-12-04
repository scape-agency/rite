# =============================================================================
# Test: list_chunk_iter
# =============================================================================

"""
Tests for rite.collections.list.list_chunk_iter.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.collections.list.list_chunk_iter import list_chunk_iter

# =============================================================================
# Test Functions
# =============================================================================


def test_list_chunk_iter() -> None:
    """Lazy chunks over any iterable."""
    # Import | Standard Library
    import itertools

    assert list(list_chunk_iter(range(5), 2)) == [[0, 1], [2, 3], [4]]
    assert list(list_chunk_iter([], 3)) == []
    assert list(list_chunk_iter("abc", 5)) == [["a", "b", "c"]]
    endless = list_chunk_iter(itertools.count(), 3)
    assert next(endless) == [0, 1, 2]
    assert next(endless) == [3, 4, 5]


@pytest.mark.parametrize("size", [0, -1, 1.5, True, "2"])
def test_list_chunk_iter_bad_size(size: object) -> None:
    """A non-positive or non-integer size raises at once."""
    with pytest.raises(ValueError):
        list_chunk_iter([1, 2], size)  # type: ignore[arg-type]
