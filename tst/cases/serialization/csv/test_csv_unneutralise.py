# =============================================================================
# Test: csv_unneutralise
# =============================================================================

"""
Tests for rite.serialization.csv.csv_unneutralise.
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
from rite.serialization.csv.csv_neutralise import csv_neutralise
from rite.serialization.csv.csv_unneutralise import csv_unneutralise

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("cell", "expected"),
    [
        ("'=SUM(A1)", "=SUM(A1)"),
        ("'+1", "+1"),
        ("'-1", "-1"),
        ("'@x", "@x"),
        ("'\tx", "\tx"),
        ("'\rx", "\rx"),
        ("'plain", "'plain"),
        ("'", "'"),
        ("''=x", "''=x"),
        ("=x", "=x"),
        ("", ""),
        (None, ""),
        (12, "12"),
        (" 'x ", " 'x "),
    ],
)
def test_unneutralise(cell: Any, expected: str) -> None:
    """Only an apostrophe before a formula character goes."""
    assert csv_unneutralise(cell) == expected


@pytest.mark.parametrize(
    ("cell", "expected"),
    [
        ("'-5 ", "-5"),
        (" '-5 ", "'-5"),
        ("'\t x", "x"),
        ("  a  ", "a"),
        (None, ""),
    ],
)
def test_unneutralise_strip(cell: Any, expected: str) -> None:
    """``strip`` trims after the apostrophe is dropped."""
    assert csv_unneutralise(cell, strip=True) == expected


@pytest.mark.parametrize(
    "text", ["=1+1", "-5", "@SUM", "\tx", "\rx", "plain", "'q", ""]
)
def test_round_trip(text: str) -> None:
    """Unneutralise undoes neutralise for text."""
    assert csv_unneutralise(csv_neutralise(text)) == text
