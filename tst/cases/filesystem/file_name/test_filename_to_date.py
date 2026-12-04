# =============================================================================
# Test: filename_to_date
# =============================================================================

"""
Tests for rite.filesystem.file_name.filename_to_date.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timedelta, timezone

# Import | Local Modules
from rite.filesystem.file_name.filename_to_date import filename_to_date

# =============================================================================
# Test Functions
# =============================================================================


def test_default_format() -> None:
    """A date in the default format is parsed."""
    assert filename_to_date("backup_2024-01-15-120530.tar") == datetime(
        2024, 1, 15, 12, 5, 30
    )


def test_last_and_first() -> None:
    """The last match wins unless last=False."""
    name = "2020-01-01_db_2024-05-01"
    assert filename_to_date(name, "%Y-%m-%d") == datetime(2024, 5, 1)
    assert filename_to_date(name, "%Y-%m-%d", last=False) == datetime(
        2020, 1, 1
    )


def test_invalid_match_skipped() -> None:
    """A match that is no real date is skipped."""
    name = "a-2024-05-01-b-2024-13-01"
    assert filename_to_date(name, "%Y-%m-%d") == datetime(2024, 5, 1)
    assert filename_to_date("2024-13-45", "%Y-%m-%d") is None


def test_default_value() -> None:
    """default is returned when no date parses."""
    epoch = datetime(1970, 1, 1)
    assert filename_to_date("plain.txt", default=epoch) == epoch
    assert filename_to_date("plain.txt") is None


def test_timezone_and_naive() -> None:
    """Aware results stay aware unless naive=True."""
    aware = filename_to_date("x-2024-05-01T10:00+0000", "%Y-%m-%dT%H:%M%z")
    assert aware == datetime(2024, 5, 1, 10, tzinfo=timezone(timedelta(0)))
    naive = filename_to_date(
        "x-2024-05-01T10:00+0000",
        "%Y-%m-%dT%H:%M%z",
        naive=True,
    )
    assert naive is not None
    assert naive.tzinfo is None
    assert naive == aware.astimezone().replace(tzinfo=None)  # type: ignore[union-attr]
    plain = filename_to_date("2024-05-01", "%Y-%m-%d", naive=True)
    assert plain == datetime(2024, 5, 1)
