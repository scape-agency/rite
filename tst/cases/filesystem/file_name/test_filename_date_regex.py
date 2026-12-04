# =============================================================================
# Test: filename_date_regex
# =============================================================================

"""
Tests for rite.filesystem.file_name.filename_date_regex.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.file_name.filename_date_regex import (
    DATE_DIRECTIVES,
    filename_date_regex,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_twenty_directives() -> None:
    """Twenty directives plus %% are supported."""
    assert len(DATE_DIRECTIVES) == 21


@pytest.mark.parametrize(
    ("date_format", "text", "expected"),
    [
        ("%Y-%m-%d", "db-2024-05-01.gz", "2024-05-01"),
        ("%y%m%d", "x240501y", "240501"),
        ("%d %b %Y", "on 01 May 2024!", "01 May 2024"),
        ("%A %B", "Wednesday January", "Wednesday January"),
        ("%I:%M %p", "at 10:15 pm", "10:15 pm"),
        ("%H%M%S.%f", "t101500.123456", "101500.123456"),
        ("%j-%U-%W-%w", "123-05-06-3", "123-05-06-3"),
        ("%Y%z", "2024+0130", "2024+0130"),
        ("%Y %Z", "2024 UTC", "2024 UTC"),
        ("%a", "Wed", "Wed"),
        ("%Y.%m", "2024.05", "2024.05"),
    ],
)
def test_matches(date_format: str, text: str, expected: str) -> None:
    """Each directive matches its kind of text."""
    match = filename_date_regex(date_format).search(text)
    assert match is not None
    assert match.group(1) == expected


def test_literal_percent() -> None:
    """``%%Y`` is the literal text ``%Y``, not a year."""
    pattern = filename_date_regex("%%Y-%Y")
    assert pattern.search("%Y-2024") is not None
    assert pattern.search("2023-2024") is None


def test_regex_characters_literal() -> None:
    """Regex characters in the format are literal."""
    pattern = filename_date_regex("(%Y)")
    assert pattern.search("(2024)") is not None
    assert pattern.search("2024") is None
    assert filename_date_regex("%Y.%m").search("2024x05") is None


def test_unknown_directive_literal() -> None:
    """An unsupported directive is matched literally."""
    assert filename_date_regex("%Q%Y").search("%Q2024") is not None
