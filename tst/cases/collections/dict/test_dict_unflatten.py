# =============================================================================
# Test: dict_unflatten
# =============================================================================

"""
Tests for rite.collections.dict.dict_unflatten.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.collections.dict.dict_unflatten import dict_unflatten

# =============================================================================
# Test Functions
# =============================================================================


def test_dict_unflatten() -> None:
    """Compound keys rebuild nested dicts."""
    assert dict_unflatten({"a.b": 1, "a.c.d": 2, "e": 3}) == {
        "a": {"b": 1, "c": {"d": 2}},
        "e": 3,
    }
    assert dict_unflatten({"a__b": 1}, separator="__") == {"a": {"b": 1}}
    assert dict_unflatten({}) == {}
    assert dict_unflatten({"ü.ñ": "x"}) == {"ü": {"ñ": "x"}}


@pytest.mark.parametrize(
    "flat",
    [
        {"a": 1, "a.b": 2},
        {"a.b": 2, "a": 1},
        {"a": {"x": 1}, "a.b": 2},
    ],
)
def test_dict_unflatten_conflicts(flat: dict[str, object]) -> None:
    """Keys that claim the same place raise and leave input alone."""
    before = repr(flat)
    with pytest.raises(ValueError, match="key conflict"):
        dict_unflatten(flat)
    assert repr(flat) == before


def test_dict_unflatten_empty_separator() -> None:
    """An empty separator is refused."""
    with pytest.raises(ValueError):
        dict_unflatten({"a": 1}, separator="")
