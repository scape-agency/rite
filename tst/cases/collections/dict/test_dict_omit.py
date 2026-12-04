# =============================================================================
# Test: dict_omit
# =============================================================================

"""
Tests for rite.collections.dict.dict_omit.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from types import MappingProxyType

# Import | Local Modules
from rite.collections.dict.dict_omit import dict_omit

# =============================================================================
# Test Functions
# =============================================================================


def test_dict_omit() -> None:
    """The listed keys go; the rest stays."""
    assert dict_omit({"a": 1, "b": 2, "c": 3}, ["b", "x"]) == {"a": 1, "c": 3}
    assert dict_omit({"a": 1}, []) == {"a": 1}
    assert dict_omit(MappingProxyType({"a": 1}), ("a",)) == {}
