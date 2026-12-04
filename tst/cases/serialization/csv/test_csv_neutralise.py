# =============================================================================
# Test: csv_neutralise / csv_neutralise_row
# =============================================================================

"""
Tests for rite.serialization.csv.csv_neutralise and csv_neutralise_row.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import datetime
from decimal import Decimal

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.csv.csv_neutralise import (
    CSV_FORMULA_PREFIXES,
    csv_neutralise,
)
from rite.serialization.csv.csv_neutralise_row import csv_neutralise_row

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "text",
    [
        "=1+1",
        '=HYPERLINK("http://evil","x")',
        "+cmd|' /C calc'!A0",
        "-2+3",
        "@SUM(A1)",
        "\tTAB",
        "\rCR",
        "-5",
        "+3.5",
    ],
)
def test_formula_text_prefixed(text: str) -> None:
    """Text starting like a formula gets an apostrophe."""
    assert csv_neutralise(text) == "'" + text


@pytest.mark.parametrize(
    "value",
    [0, -5, 3.5, Decimal("-1.5"), float("nan"), float("-inf")],
)
def test_numbers_stay_numbers(value: object) -> None:
    """Numbers are returned unchanged (not as text)."""
    assert csv_neutralise(value) is value


def test_other_values() -> None:
    """None, bools, dates and safe text."""
    assert csv_neutralise(None) == ""
    assert csv_neutralise(True) == "True"
    assert csv_neutralise(datetime.date(2024, 5, 1)) == "2024-05-01"
    assert csv_neutralise("plain") == "plain"
    assert csv_neutralise("a=b") == "a=b"
    assert csv_neutralise(" =x") == " =x"
    assert csv_neutralise("") == ""


@pytest.mark.parametrize(
    ("text", "kept"),
    [
        ("-12", True),
        ("+3.5", True),
        ("-1e6", True),
        ("-.5", True),
        ("-1-1", False),
        ("-", False),
        ("=1", False),
        ("-1+cmd", False),
    ],
)
def test_keep_number_strings(text: str, kept: bool) -> None:
    """keep_number_strings leaves plain number text alone."""
    expected = text if kept else "'" + text
    assert csv_neutralise(text, keep_number_strings=True) == expected


def test_prefixes_constant() -> None:
    """The six OWASP prefixes."""
    assert CSV_FORMULA_PREFIXES == ("=", "+", "-", "@", "\t", "\r")


def test_row_list_and_mapping() -> None:
    """Rows of cells and dict rows are neutralised."""
    assert csv_neutralise_row(["=1+1", 2, None]) == ["'=1+1", 2, ""]
    assert csv_neutralise_row(("-1",), keep_number_strings=True) == ["-1"]
    assert csv_neutralise_row({"a": "@x", "b": 1}) == {"a": "'@x", "b": 1}
    assert csv_neutralise_row({"a": "-1"}, keep_number_strings=True) == {
        "a": "-1"
    }
    assert csv_neutralise_row(iter(["+x"])) == ["'+x"]
