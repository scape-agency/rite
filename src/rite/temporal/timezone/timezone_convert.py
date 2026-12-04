# =============================================================================
# Docstring
# =============================================================================

"""
Timezone Convert
================

Convert datetime to different timezone.

Examples
--------
>>> from rite.temporal.timezone import timezone_convert
>>> from datetime import datetime, timezone
>>> dt = datetime.now(timezone.utc)
>>> timezone_convert(dt, "America/New_York")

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


def timezone_convert(dt: datetime, target_tz: str | tzinfo) -> datetime:
    """
    Convert datetime to target timezone.

    Args:
        dt: Datetime object. A naive one is read as UTC (not as the
            host's local time, which differs per machine).
        target_tz: Target timezone: an IANA name or any ``tzinfo``.

    Returns:
        The same instant in the target timezone.

    Raises:
        zoneinfo.ZoneInfoNotFoundError: For an unknown zone name.

    Examples:
        >>> from datetime import datetime, timezone
        >>> dt = datetime(2024, 12, 27, 12, 0, tzinfo=timezone.utc)
        >>> timezone_convert(dt, "America/New_York").hour
        7
        >>> timezone_convert(datetime(2024, 12, 27, 12, 0), "Asia/Tokyo").hour
        21
    """
    zone = ZoneInfo(target_tz) if isinstance(target_tz, str) else target_tz
    if dt.tzinfo is None or dt.utcoffset() is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(zone)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["timezone_convert"]
