# =============================================================================
# Test: dict_check_keys
# =============================================================================

"""
Tests for rite.collections.dict.dict_check_keys.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from types import MappingProxyType

# Import | Libraries
import pytest

# Import | Local Modules
from rite.collections.dict.dict_check_keys import dict_check_keys

# =============================================================================
# Test Functions
# =============================================================================


def test_dict_check_keys_passes() -> None:
    """Required present, others allowed or unrestricted."""
    dict_check_keys({"a": 1, "b": 2}, ["a"], ["b"])
    dict_check_keys({"a": 1, "z": 2}, ["a"])
    dict_check_keys({}, (), ())
    dict_check_keys(MappingProxyType({"a": 1}), iter(["a"]), iter([]))


def test_dict_check_keys_missing() -> None:
    """Missing keys are listed in required order."""
    with pytest.raises(
        ValueError, match=r"^q\[1\] misses required key\(s\): \['c', 'a'\]\.$"
    ):
        dict_check_keys({"b": 1}, ["c", "a", "b"], path="q[1]")


def test_dict_check_keys_unknown() -> None:
    """Unknown keys are listed sorted."""
    with pytest.raises(
        ValueError, match=r"^data has unknown key\(s\): \['1', 'x', 'y'\]\.$"
    ):
        dict_check_keys({"y": 0, "a": 0, "x": 0, 1: 0}, ["a"], [])


@pytest.mark.parametrize("data", [None, [("a", 1)], "a"])
def test_dict_check_keys_not_mapping(data: object) -> None:
    """A non-mapping is refused."""
    with pytest.raises(ValueError, match="is not an object"):
        dict_check_keys(data, ["a"])
