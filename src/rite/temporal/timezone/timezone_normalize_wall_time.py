# =============================================================================
# Docstring
# =============================================================================

"""
Normalize Wall Time
===================

Attach a timezone to a wall-clock time, resolving daylight-saving gaps.

Examples
--------
>>> from datetime import datetime
>>> from zoneinfo import ZoneInfo
>>> from rite.temporal.timezone import timezone_normalize_wall_time
>>> timezone_normalize_wall_time(
...     datetime(2026, 3, 29, 2, 30), ZoneInfo("Europe/Amsterdam")
... ).isoformat()
'2026-03-29T03:30:00+02:00'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timezone, tzinfo

# =============================================================================
# Functions
# =============================================================================


def timezone_normalize_wall_time(value: datetime, zone: tzinfo) -> datetime:
    """
    Return ``value`` as an aware datetime in ``zone``, resolving DST gaps.

    A naive ``value`` is read as wall-clock time in ``zone``. When that
    wall time does not exist there (the hour skipped when daylight-saving
    time starts) it is interpreted with the UTC offset in force before
    the gap, as RFC 5545 section 3.3.5 and PEP 495 (``fold=0``)
    prescribe, which moves it forward by the length of the gap: 02:30 on
    the spring-forward day in Europe/Amsterdam becomes 03:30+02:00.
    Existing wall times come back unchanged (an ambiguous one keeps its
    ``fold``). An aware ``value`` is converted to ``zone``.

    Args:
        value: The wall-clock time (naive) or an aware datetime.
        zone: The timezone the wall time belongs to.

    Returns:
        An aware datetime in ``zone`` that denotes a real instant.

    Examples:
        >>> from zoneinfo import ZoneInfo
        >>> zone = ZoneInfo("Europe/Amsterdam")
        >>> timezone_normalize_wall_time(datetime(2026, 7, 1, 9), zone).hour
        9
    """
    if value.tzinfo is not None and value.utcoffset() is not None:
        return value.astimezone(zone)
    local = value.replace(tzinfo=zone)
    # Round-tripping through UTC maps a nonexistent wall time onto the
    # instant its pre-gap offset denotes and leaves existing times alone.
    return local.astimezone(timezone.utc).astimezone(zone)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["timezone_normalize_wall_time"]
