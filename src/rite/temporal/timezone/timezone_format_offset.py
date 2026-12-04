# =============================================================================
# Docstring
# =============================================================================

"""
Timezone Offset Formatter
=========================

Write a timezone's UTC offset as ``UTC+05:30``.

Examples
--------
>>> from datetime import datetime, timezone
>>> from rite.temporal.timezone import timezone_format_offset
>>> timezone_format_offset("Asia/Kolkata")
'UTC+05:30'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timezone, tzinfo
from zoneinfo import ZoneInfo

# =============================================================================
# Functions
# =============================================================================


def timezone_format_offset(
    tz: str | tzinfo,
    at: datetime | None = None,
) -> str:
    """
    Format a timezone's UTC offset as ``"UTC±HH:MM"`` (``"UTC"`` for 0).

    The offset of a zone with daylight-saving time depends on the date,
    so it is taken at ``at`` (default: now). Historic offsets with
    seconds are written ``UTC±HH:MM:SS``.

    Args:
        tz: An IANA name (``"America/New_York"``) or any ``tzinfo``.
        at: The moment to take the offset at; a naive one is read as
            UTC. Defaults to now.

    Returns:
        The offset text.

    Raises:
        zoneinfo.ZoneInfoNotFoundError: For an unknown zone name.
        ValueError: For a malformed zone name.

    Examples:
        >>> winter = datetime(2024, 1, 15, tzinfo=timezone.utc)
        >>> timezone_format_offset("America/New_York", winter)
        'UTC-05:00'
        >>> timezone_format_offset("UTC")
        'UTC'
    """
    zone = ZoneInfo(tz) if isinstance(tz, str) else tz
    moment = at if at is not None else datetime.now(timezone.utc)
    if moment.tzinfo is None or moment.utcoffset() is None:
        moment = moment.replace(tzinfo=timezone.utc)
    offset = moment.astimezone(zone).utcoffset()
    total = int(offset.total_seconds()) if offset is not None else 0
    if total == 0:
        return "UTC"
    sign = "+" if total > 0 else "-"
    hours, rest = divmod(abs(total), 3600)
    minutes, seconds = divmod(rest, 60)
    text = f"UTC{sign}{hours:02d}:{minutes:02d}"
    return f"{text}:{seconds:02d}" if seconds else text


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["timezone_format_offset"]
