# =============================================================================
# Test: list_first
# =============================================================================

"""
Tests for rite.collections.list.list_first.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.collections.list.list_first import list_first

# =============================================================================
# Test Functions
# =============================================================================


def test_list_first() -> None:
    """First item, first match, default."""
    # Import | Standard Library
    import itertools

    assert list_first([3, 4]) == 3
    assert list_first([1, 2, 3, 4], lambda n: n % 2 == 0) == 2
    assert list_first([], default="none") == "none"
    assert list_first([1, 3], lambda n: n > 5) is None
    assert list_first(itertools.count(10), lambda n: n > 12) == 13
    assert list_first([None, 1]) is None
