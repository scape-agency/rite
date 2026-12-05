# =============================================================================
# Test: format_date_long
# =============================================================================

"""
Tests for rite.temporal.formatting.format_date_long.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import datetime as dt

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.formatting.format_date_long import (
    DATE_LONG_LANGUAGES,
    format_date_long,
)

# =============================================================================
# Test Functions
# =============================================================================

DAY = dt.date(2026, 3, 2)


@pytest.mark.parametrize(
    ("locale", "expected"),
    [
        ("en-GB", "2 March 2026"),
        ("en", "2 March 2026"),
        ("en-US", "March 2, 2026"),
        ("en_us", "March 2, 2026"),
        ("nl-NL", "2 maart 2026"),
        ("de-AT", "2. März 2026"),
        ("fr", "2 mars 2026"),
        ("es", "2 de marzo de 2026"),
        ("pt-BR", "2 de março de 2026"),
        ("it", "2 marzo 2026"),
        ("da", "2. marts 2026"),
        ("sv", "2 mars 2026"),
        ("nb", "2. mars 2026"),
        ("no", "2. mars 2026"),
        ("fi", "2. maaliskuuta 2026"),
        ("pl", "2 marca 2026"),
        ("cs", "2. března 2026"),
        ("ja", "2026年3月2日"),
        ("zh-Hant-TW", "2026年3月2日"),
        ("xx-YY", "2 March 2026"),
        ("", "2 March 2026"),
    ],
)
def test_format_date_long(locale: str, expected: str) -> None:
    """Month names by language, pattern by full tag or language."""
    assert format_date_long(DAY, locale) == expected


def test_default_is_today() -> None:
    """Without a date, today is written."""
    before = format_date_long(dt.date.today(), "en")
    written = format_date_long(locale="en")
    assert written in {before, format_date_long(dt.date.today(), "en")}


def test_datetime_and_languages() -> None:
    """A datetime gives its date part; the language set is public."""
    assert format_date_long(dt.datetime(2026, 12, 31, 23, 0)) == (
        "31 December 2026"
    )
    assert {"en", "nl", "ja", "zh", "no"} <= DATE_LONG_LANGUAGES
