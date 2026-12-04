# =============================================================================
# Test: dict_deep_get
# =============================================================================

"""
Tests for rite.collections.dict.dict_deep_get.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.collections.dict.dict_deep_get import (
    dict_deep_get,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_dict_deep_get() -> None:
    """Test dict_deep_get() function."""
    # Nested get
    data = {
        "user": {"profile": {"name": "John", "age": 30}},
    }
    result = dict_deep_get(data, ["user", "profile", "name"])
    assert result == "John"

    # Single level
    result = dict_deep_get({"a": 1}, ["a"])
    assert result == 1

    # Default value for missing key
    result = dict_deep_get(data, ["user", "missing"], default="N/A")
    assert result == "N/A"


def test_dict_deep_get_mappings_and_sequences() -> None:
    """Any Mapping, list/tuple indexes, negative and out-of-range."""
    # Import | Standard Library
    from types import MappingProxyType

    data = MappingProxyType({"items": [{"id": 1}, ({"id": 2},)]})
    assert dict_deep_get(data, ["items", 0, "id"]) == 1
    assert dict_deep_get(data, ["items", -1, 0, "id"]) == 2
    assert dict_deep_get(data, ["items", 5], "x") == "x"
    assert dict_deep_get(data, ["items", -3], "x") == "x"
    assert dict_deep_get(data, ["items", "0"], "x") == "x"
    assert dict_deep_get(data, ["items", True], "x") == "x"
    assert dict_deep_get({"s": "abc"}, ["s", 0], "x") == "x"


def test_dict_deep_get_string_path_and_none() -> None:
    """Dotted paths, custom separator, none_is_missing."""
    data = {"a": {"b": None, "c": {"d": 4}}}
    assert dict_deep_get(data, "a.c.d") == 4
    assert dict_deep_get(data, "a/c/d", sep="/") == 4
    assert dict_deep_get(data, "a.b", "dflt") is None
    assert dict_deep_get(data, "a.b", "dflt", none_is_missing=True) == "dflt"
    assert dict_deep_get(data, "a.b.c", "dflt") == "dflt"
    assert dict_deep_get({"ä": {"ü": 1}}, "ä.ü") == 1
    assert dict_deep_get(data, []) is data
