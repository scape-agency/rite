# =============================================================================
# Docstring
# =============================================================================

"""
As UTC Instant
==============

Convert aware datetimes to UTC so that subtraction and ordering are real.

Examples
--------
>>> from datetime import datetime
>>> from zoneinfo import ZoneInfo
>>> from rite.temporal.timezone import timezone_as_utc_instant
>>> zone = ZoneInfo("Europe/Amsterdam")
>>> end = datetime(2026, 10, 25, 3, 30, tzinfo=zone)
>>> start = datetime(2026, 10, 25, 1, 30, tzinfo=zone)
>>> timezone_as_utc_instant(end) - timezone_as_utc_instant(start)
datetime.timedelta(seconds=10800)

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date, datetime, timezone
from typing import cast, TypeVar

# =============================================================================
# Types
# =============================================================================

_Value = TypeVar("_Value", bound=date)

# =============================================================================
# Functions
# =============================================================================


def timezone_as_utc_instant(value: _Value) -> _Value:
    """
    Return an aware datetime in UTC; anything else unchanged.

    Python compares and subtracts two aware datetimes that share a tzinfo
    by wall clock, ignoring ``fold`` and the UTC offset, so across a DST
    change ``end - start`` is an hour off and ``02:15`` in the repeated
    hour sorts before ``02:45`` of the first pass. Converting both sides
    to UTC first gives the elapsed time and the real order. Naive
    datetimes and plain dates are returned as they are.

    Args:
        value: A date or datetime.

    Returns:
        The UTC datetime, or ``value`` itself.

    Examples:
        >>> timezone_as_utc_instant(date(2026, 1, 1))
        datetime.date(2026, 1, 1)
    """
    if isinstance(value, datetime) and value.utcoffset() is not None:
        # astimezone keeps the datetime (sub)class, so this is a _Value.
        return cast(_Value, value.astimezone(timezone.utc))
    return value


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["timezone_as_utc_instant"]
