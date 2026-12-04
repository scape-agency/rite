# =============================================================================
# Test: dict_flatten
# =============================================================================

"""
Tests for rite.collections.dict.dict_flatten.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from types import MappingProxyType

# Import | Local Modules
from rite.collections.dict.dict_flatten import dict_flatten

# =============================================================================
# Test Functions
# =============================================================================


def test_dict_flatten() -> None:
    """Nested mappings flatten to compound keys."""
    data = {"a": {"b": 1, "c": {"d": 2}}, "e": [3], "f": {}}
    assert dict_flatten(data) == {"a.b": 1, "a.c.d": 2, "e": [3]}
    assert dict_flatten(data, separator="__") == {
        "a__b": 1,
        "a__c__d": 2,
        "e": [3],
    }
    assert dict_flatten({}) == {}
    assert dict_flatten({1: {2: "x"}}) == {"1.2": "x"}
    assert dict_flatten(
        MappingProxyType({"m": MappingProxyType({"n": 1})})
    ) == {"m.n": 1}
    assert dict_flatten({"b": 1}, parent_key="root") == {"root.b": 1}
