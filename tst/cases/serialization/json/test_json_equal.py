# =============================================================================
# Test: json_equal
# =============================================================================

"""
Tests for rite.serialization.json.json_equal.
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
from rite.serialization.json.json_equal import json_equal

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("left", "right", "expected"),
    [
        (1, 1.0, True),
        (True, True, True),
        (True, 1, False),
        (0, False, False),
        (False, 0.0, False),
        ([[1]], [[True]], False),
        ([1, [2]], (1, (2,)), True),
        ([1, 2], [1], False),
        ({"a": [1, {"b": None}]}, {"a": [1.0, {"b": None}]}, True),
        ({"a": 1}, {"a": True}, False),
        ({"a": 1}, {"b": 1}, False),
        (MappingProxyType({"a": 1}), {"a": 1}, True),
        ({"a": 1}, [("a", 1)], False),
        ("1", 1, False),
        (None, None, True),
        (float("nan"), float("nan"), False),
    ],
)
def test_json_equal(left: object, right: object, expected: bool) -> None:
    """Booleans never equal numbers, at any depth."""
    assert json_equal(left, right) is expected
    assert json_equal(right, left) is expected
