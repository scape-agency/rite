# =============================================================================
# Docstring
# =============================================================================

"""
iCalendar Format UTC
====================

Write a datetime as an RFC 5545 UTC date-time (``20260101T090000Z``).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timezone
from typing import Literal

# =============================================================================
# Constants
# =============================================================================

#: The ``strftime`` format of an RFC 5545 UTC date-time.
ICAL_UTC_FORMAT: str = "%Y%m%dT%H%M%SZ"

# =============================================================================
# Functions
# =============================================================================


def ical_format_utc(
    value: datetime,
    *,
    naive: Literal["utc", "local"] = "utc",
) -> str:
    """
    Return ``value`` as an RFC 5545 UTC date-time.

    An aware datetime is converted to UTC. A naive one is read as UTC
    (``naive="utc"``, the default) or as the machine's local time
    (``naive="local"``). Microseconds are dropped.

    Args:
        value: The datetime.
        naive: How a naive datetime is read.

    Returns:
        The date-time, for example ``20260101T090000Z``.

    Raises:
        ValueError: When ``naive`` is neither ``"utc"`` nor ``"local"``.

    Example:
        >>> from datetime import datetime, timedelta, timezone
        >>> ical_format_utc(datetime(2026, 1, 1, 9, 0))
        '20260101T090000Z'
        >>> cet = timezone(timedelta(hours=1))
        >>> ical_format_utc(datetime(2026, 1, 1, 10, 0, tzinfo=cet))
        '20260101T090000Z'
    """
    if naive not in ("utc", "local"):
        raise ValueError(f"naive must be 'utc' or 'local', not {naive!r}")
    if value.tzinfo is None and naive == "utc":
        value = value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc).strftime(ICAL_UTC_FORMAT)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "ICAL_UTC_FORMAT",
    "ical_format_utc",
]
