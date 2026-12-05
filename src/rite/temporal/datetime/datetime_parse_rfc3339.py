# =============================================================================
# Docstring
# =============================================================================

"""
Datetime Parse RFC 3339
=======================

Read an RFC 3339 date-time strictly: full date, time and offset.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timedelta, timezone
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

_RFC3339 = re.compile(
    r"([0-9]{4})-([0-9]{2})-([0-9]{2})[Tt]"
    r"([0-9]{2}):([0-9]{2}):([0-9]{2})(?:\.([0-9]+))?"
    r"([Zz]|[+-][0-9]{2}:[0-9]{2})"
)

# =============================================================================
# Functions
# =============================================================================


def datetime_parse_rfc3339(
    value: Any,
    *,
    to_utc: bool = True,
) -> datetime | None:
    """
    Return the RFC 3339 ``date-time`` in ``value``, or ``None``.

    Only the RFC 3339 section 5.6 form is read:
    ``YYYY-MM-DDTHH:MM:SS[.fraction](Z|+HH:MM|-HH:MM)``, with ASCII
    digits, ``T``/``t`` between date and time and ``Z``/``z`` for
    UTC. A missing offset, a bare date, a space for ``T``, week or
    ordinal dates, an offset without its colon, out-of-range fields
    (``24:00``, February 30th, an offset of 24 hours or with 60
    minutes) and leap seconds (``:60``, which ``datetime`` cannot
    hold) all give ``None``; see ``datetime_parse_iso`` for a
    lenient reader. A fraction is cut to microseconds. ``-00:00``
    reads as UTC.

    Args:
        value: The text (anything that is not a string gives
            ``None``).
        to_utc: Convert the result to UTC; when ``False`` it keeps
            the offset it was written with.

    Returns:
        An aware datetime, or ``None``.

    Examples:
        >>> datetime_parse_rfc3339("2026-12-05T10:30:00Z")
        datetime.datetime(2026, 12, 5, 10, 30, tzinfo=datetime.timezone.utc)
        >>> datetime_parse_rfc3339("2026-12-05T12:30:00.5+02:00")
        datetime.datetime(2026, 12, 5, 10, 30, 0, 500000, tzinfo=datetime.timezone.utc)
        >>> datetime_parse_rfc3339("2026-12-05 10:30:00") is None
        True
    """
    if not isinstance(value, str):
        return None
    match = _RFC3339.fullmatch(value)
    if match is None:
        return None
    year, month, day, hour, minute, second, fraction, zone = match.groups()
    micro = int((fraction or "")[:6].ljust(6, "0"))
    if zone in ("Z", "z"):
        offset = timezone.utc
    else:
        hours, minutes = int(zone[1:3]), int(zone[4:6])
        if minutes > 59:
            return None
        delta = timedelta(hours=hours, minutes=minutes)
        try:
            offset = timezone(-delta if zone[0] == "-" else delta)
        except ValueError:
            return None
    try:
        result = datetime(
            int(year),
            int(month),
            int(day),
            int(hour),
            int(minute),
            int(second),
            micro,
            tzinfo=offset,
        )
    except ValueError:
        return None
    return result.astimezone(timezone.utc) if to_utc else result


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["datetime_parse_rfc3339"]
