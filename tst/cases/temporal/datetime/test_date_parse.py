# =============================================================================
# Test: date_parse
# =============================================================================

"""
Tests for rite.temporal.datetime.date_parse.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date, datetime

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.datetime.date_parse import DATE_FORMATS, date_parse

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, expected",
    [
        ("2026-01-31", date(2026, 1, 31)),
        ("31-01-2026", date(2026, 1, 31)),
        ("31/01/2026", date(2026, 1, 31)),
        ("31.01.2026", date(2026, 1, 31)),
        ("20260131", date(2026, 1, 31)),
        (" 31-01-2026 ", date(2026, 1, 31)),
        ("1-2-2026", date(2026, 2, 1)),
        ("01/02/2026", date(2026, 2, 1)),
        ("2026-01-31T10:00:00", date(2026, 1, 31)),
        ("2026-01-31 10:00", date(2026, 1, 31)),
        ("31-01-2026 23:59:59", date(2026, 1, 31)),
        ("20260131T101500", date(2026, 1, 31)),
        (20260131, date(2026, 1, 31)),
        (datetime(2026, 2, 1, 9), date(2026, 2, 1)),
        (date(2026, 2, 1), date(2026, 2, 1)),
    ],
)
def test_date_parse(value: object, expected: date) -> None:
    """Every default format, time parts and date objects."""
    result = date_parse(value)
    assert result == expected
    assert type(result) is date


@pytest.mark.parametrize(
    "value",
    [
        "",
        "  ",
        "31-13-2026",
        "2026-02-30",
        "31 januari",
        "01/31/2026",
        "2026/01/31",
        "soon",
        None,
    ],
)
def test_date_parse_refused(value: object) -> None:
    """Text that is no date raises ValueError, or gives the default."""
    with pytest.raises(ValueError, match="Cannot parse date"):
        date_parse(value)
    assert date_parse(value, default=None) is None


def test_date_parse_formats() -> None:
    """The formats can be replaced or extended."""
    assert date_parse("01/31/2026", formats=("%m/%d/%Y",)) == date(
        2026, 1, 31
    )
    with pytest.raises(ValueError):
        date_parse("31-01-2026", formats=("%Y-%m-%d",))
    extended = (*DATE_FORMATS, "%Y/%m/%d")
    assert date_parse("2026/01/31", formats=extended) == date(2026, 1, 31)


def test_date_parse_cuts_long_text_at_a_space() -> None:
    """Text over ten characters is cut at its first space (a time part)."""
    assert date_parse("31 Jan 26", formats=("%d %b %y",)) == date(
        2026, 1, 31
    )
    with pytest.raises(ValueError):
        date_parse("31 Jan 2026", formats=("%d %b %Y",))
