# =============================================================================
# Test: dict_rename_keys
# =============================================================================

"""
Tests for rite.collections.dict.dict_rename_keys.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from types import MappingProxyType

# Import | Local Modules
from rite.collections.dict.dict_rename_keys import dict_rename_keys

# =============================================================================
# Test Functions
# =============================================================================


def test_dict_rename_keys() -> None:
    """Keys are renamed; collisions keep the later value."""
    assert dict_rename_keys({"a": 1, "b": 2}, {"a": "x"}) == {"x": 1, "b": 2}
    assert dict_rename_keys({"a": 1, "b": 2}, {"a": "b"}) == {"b": 2}
    assert dict_rename_keys(MappingProxyType({}), {"a": "b"}) == {}
