# =============================================================================
# Test: dict_deep_set
# =============================================================================

"""
Tests for rite.collections.dict.dict_deep_set.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.collections.dict.dict_deep_set import (
    dict_deep_set,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_dict_deep_set() -> None:
    """Test dict_deep_set() function."""
    # Create nested structure
    d1: dict[str, dict] = {}
    dict_deep_set(d1, ["user", "profile", "name"], "John")
    assert d1 == {"user": {"profile": {"name": "John"}}}

    # Update existing nested value
    d2 = {"user": {"profile": {"name": "Jane"}}}
    dict_deep_set(d2, ["user", "profile", "name"], "John")
    assert d2 == {"user": {"profile": {"name": "John"}}}

    # Add to existing structure
    d3 = {"user": {"profile": {"name": "John"}}}
    dict_deep_set(d3, ["user", "profile", "age"], 30)
    assert d3 == {"user": {"profile": {"name": "John", "age": 30}}}


def test_dict_deep_set_string_path_and_empty() -> None:
    """Dotted paths work; an empty path raises; non-dicts are replaced."""
    target: dict[str, object] = {"a": 5}
    dict_deep_set(target, "a.b.c", 1)
    assert target == {"a": {"b": {"c": 1}}}
    dict_deep_set(target, "a/x", 2, sep="/")
    assert target["a"] == {"b": {"c": 1}, "x": 2}
    dict_deep_set(target, iter(["z"]), 3)
    assert target["z"] == 3
    with pytest.raises(ValueError):
        dict_deep_set(target, [], 1)
