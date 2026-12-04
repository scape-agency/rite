# =============================================================================
# Test: dict_remove_none
# =============================================================================

"""
Tests for rite.collections.dict.dict_remove_none.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from types import MappingProxyType

# Import | Local Modules
from rite.collections.dict.dict_remove_none import dict_remove_none

# =============================================================================
# Test Functions
# =============================================================================


def test_dict_remove_none() -> None:
    """None values go; falsy values and nested None stay."""
    assert dict_remove_none({"a": 1, "b": None, "c": 0, "d": ""}) == {
        "a": 1,
        "c": 0,
        "d": "",
    }
    assert dict_remove_none({}) == {}
    assert dict_remove_none(MappingProxyType({1: None, 2: {"x": None}})) == {
        2: {"x": None}
    }


def test_dict_remove_none_exported() -> None:
    """The function is exported from the group and module packages."""
    # Import | Local Modules
    from rite.collections import dict_remove_none as from_module
    from rite.collections.dict import dict_remove_none as from_group

    assert from_module is from_group is dict_remove_none
