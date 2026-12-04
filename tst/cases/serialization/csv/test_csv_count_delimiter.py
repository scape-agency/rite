# =============================================================================
# Test: csv_count_delimiter
# =============================================================================

"""
Tests for rite.serialization.csv.csv_count_delimiter.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.csv.csv_count_delimiter import csv_count_delimiter

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "text, expected",
    [
        ("naam;plaats;bedrag", ";"),
        ("naam,plaats,bedrag", ","),
        ("naam\tplaats", "\t"),
        ("naam", ","),
        ("", ","),
        ("a;b,c", ";"),
        ("a,b;c", ";"),
        ("a\tb,c", ","),
        ("a,b\tc;d", ";"),
        ("a;b;c\n1,2,3,4,5,6\n", ";"),
        ("a;b;c\r1,2,3,4,5,6", ";"),
        ("\ufeffa,b;c,d", ","),
    ],
)
def test_count_delimiter(text: str, expected: str) -> None:
    """The most frequent in the first line; ties to the first listed."""
    assert csv_count_delimiter(text) == expected


def test_count_delimiter_options() -> None:
    """Candidates and the default can be given."""
    assert csv_count_delimiter("a|b|c", delimiters="|;") == "|"
    assert csv_count_delimiter("a b", default=";") == ";"
    assert csv_count_delimiter("a,b;c", delimiters=",;") == ","
