# =============================================================================
# Test: list_unique
# =============================================================================

"""
Tests for rite.collections.list.list_unique.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.collections.list.list_unique import (
    list_unique,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "items,expected",
    [
        ([1, 2, 2, 3, 3, 3], [1, 2, 3]),
        (["a", "b", "a", "c"], ["a", "b", "c"]),
        ([], []),
        ([1], [1]),
        ([1, 1, 1], [1]),
    ],
)
def test_list_unique(items: list, expected: list) -> None:
    """Test list_unique() with various inputs."""
    assert list_unique(items) == expected


def test_list_unique_key_and_iterables() -> None:
    """key= compares by a derived value; any iterable works."""
    assert list_unique(["a", "A", "b", "B"], key=str.lower) == ["a", "b"]
    assert list_unique(
        [{"id": 1, "v": "x"}, {"id": 1, "v": "y"}], key=lambda d: d["id"]
    ) == [{"id": 1, "v": "x"}]
    assert list_unique(iter([3, 1, 3])) == [3, 1]
    assert list_unique([int, 1, int], key=type) == [int, 1]
