# =============================================================================
# Test: dict_pick
# =============================================================================

"""
Tests for rite.collections.dict.dict_pick.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from types import MappingProxyType

# Import | Local Modules
from rite.collections.dict.dict_pick import dict_pick

# =============================================================================
# Test Functions
# =============================================================================


def test_dict_pick() -> None:
    """Only the listed keys stay, in source order."""
    assert dict_pick({"a": 1, "b": 2, "c": 3}, ["c", "a", "x"]) == {
        "a": 1,
        "c": 3,
    }
    assert dict_pick({}, ["a"]) == {}
    assert dict_pick(MappingProxyType({"a": None}), iter(["a"])) == {"a": None}
