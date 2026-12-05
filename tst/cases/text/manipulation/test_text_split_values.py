# =============================================================================
# Test: text_split_values
# =============================================================================

"""
Tests for rite.text.manipulation.text_split_values.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.manipulation.text_split_values import text_split_values

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("a, b; c | d\ne", ["a", "b", "c", "d", "e"]),
        ("a,,;;b", ["a", "b"]),
        ("  dark   blue , red", ["dark blue", "red"]),
        ("a, A, a", ["a", "A"]),
        ("", []),
        (None, []),
        (["x", None, " x ", 3], ["x", "3"]),
        (("a, b",), ["a, b"]),
        (12, ["12"]),
    ],
)
def test_split_values(value: Any, expected: list[str]) -> None:
    """Split, trimmed, distinct, in order; lists taken as parts."""
    assert text_split_values(value) == expected


def test_split_values_without_commas() -> None:
    """Names that hold a comma stay whole."""
    assert text_split_values("Doe, J.; Roe, R.|Doe, J.", commas=False) == [
        "Doe, J.",
        "Roe, R.",
    ]


def test_split_values_set() -> None:
    """A set is taken as parts too."""
    assert sorted(text_split_values({"b", "a"})) == ["a", "b"]
