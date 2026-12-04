# =============================================================================
# Test: list_compact
# =============================================================================

"""
Tests for rite.collections.list.list_compact.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.collections.list.list_compact import list_compact

# =============================================================================
# Test Functions
# =============================================================================


def test_list_compact() -> None:
    """None items go; falsy items stay."""
    assert list_compact([1, None, 0, "", False, None, 2]) == [
        1,
        0,
        "",
        False,
        2,
    ]
    assert list_compact([]) == []
    assert list_compact(x for x in (None, None)) == []
