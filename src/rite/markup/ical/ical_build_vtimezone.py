# =============================================================================
# Docstring
# =============================================================================

"""
iCalendar Build VTIMEZONE
=========================

The VTIMEZONE component (RFC 5545 section 3.6.5) of an IANA time zone,
built from ``zoneinfo``.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, MAXYEAR, MINYEAR, timedelta, timezone
from zoneinfo import ZoneInfo

# =============================================================================
# Constants
# =============================================================================

#: How many years past the start every transition is listed; a longer
#: span gets a second window around its end.
MAX_VTIMEZONE_SPAN_YEARS: int = 5

_LOCAL_FORMAT = "%Y%m%dT%H%M%S"

# UTC offsets stay below a day, so a local time at these instants still
# fits in a ``datetime``.
_EARLIEST = datetime(MINYEAR, 1, 2, tzinfo=timezone.utc)
_LATEST = datetime(MAXYEAR, 12, 31, tzinfo=timezone.utc)

# =============================================================================
# Functions
# =============================================================================


def _year_start(year: int) -> datetime:
    """Return 1 January of ``year`` (UTC), clamped to the safe range."""
    if year <= MINYEAR:
        return _EARLIEST
    if year > MAXYEAR:
        return _LATEST
    return datetime(year, 1, 1, tzinfo=timezone.utc)


def _offset(zone: ZoneInfo, moment: datetime) -> timedelta:
    """Return the UTC offset of ``zone`` at the UTC instant ``moment``."""
    return moment.astimezone(zone).utcoffset() or timedelta(0)


def _transition(zone: ZoneInfo, low: datetime, high: datetime) -> datetime:
    """Return the first second in ``(low, high]`` with ``high``'s offset."""
    target = _offset(zone, high)
    while high - low > timedelta(seconds=1):
        middle = (low + (high - low) / 2).replace(microsecond=0)
        if _offset(zone, middle) == target:
            high = middle
        else:
            low = middle
    return high


def _format_offset(offset: timedelta) -> str:
    """Return ``offset`` as an RFC 5545 UTC offset (``+0100``, ``-0330``)."""
    seconds = int(offset.total_seconds())
    sign = "-" if seconds < 0 else "+"
    hours, rest = divmod(abs(seconds), 3600)
    minutes, seconds = divmod(rest, 60)
    text = f"{sign}{hours:02d}{minutes:02d}"
    return f"{text}{seconds:02d}" if seconds else text


def _observance(
    zone: ZoneInfo, moment: datetime, offset_from: timedelta
) -> list[str]:
    """Return a STANDARD or DAYLIGHT block starting at the UTC ``moment``."""
    local = moment.astimezone(zone)
    kind = "DAYLIGHT" if local.dst() else "STANDARD"
    # DTSTART is the wall-clock time just before the change (in
    # TZOFFSETFROM), as RFC 5545 section 3.6.5 specifies.
    wall_clock = (moment + offset_from).replace(tzinfo=None)
    lines = [
        f"BEGIN:{kind}",
        f"DTSTART:{wall_clock.strftime(_LOCAL_FORMAT)}",
        f"TZOFFSETFROM:{_format_offset(offset_from)}",
        f"TZOFFSETTO:{_format_offset(_offset(zone, moment))}",
    ]
    name = local.tzname()
    if name:
        lines.append(f"TZNAME:{name}")
    lines.append(f"END:{kind}")
    return lines


def _observances(
    zone: ZoneInfo, window_start: datetime, window_end: datetime
) -> list[str]:
    """Return the observance in force at ``window_start`` and each change."""
    lines = _observance(zone, window_start, _offset(zone, window_start))
    moment = window_start
    while moment < window_end:
        following = moment + timedelta(days=1)
        before = _offset(zone, moment)
        if _offset(zone, following) != before:
            change = _transition(zone, moment, following)
            lines += _observance(zone, change, before)
        moment = following
    return lines


def ical_build_vtimezone(
    tzid: str,
    start: datetime,
    end: datetime | None = None,
) -> list[str]:
    """
    Return the content lines of the VTIMEZONE for ``tzid``.

    The observance in force a year before ``start`` and every change up
    to a year after ``end`` are listed. A span longer than
    ``MAX_VTIMEZONE_SPAN_YEARS`` lists the changes around its start and
    around its end only, so the output stays small (an event ending near
    year 9999 would otherwise walk thousands of years).

    Args:
        tzid: The IANA time zone name, for example ``Europe/Amsterdam``.
        start: The first instant the calendar refers to.
        end: The last instant the calendar refers to (default ``start``).

    Returns:
        The unfolded lines from ``BEGIN:VTIMEZONE`` to ``END:VTIMEZONE``.

    Raises:
        zoneinfo.ZoneInfoNotFoundError: When ``tzid`` is not a known zone.
        ValueError: When ``tzid`` is not a valid zone key.

    Example:
        >>> from datetime import datetime, timezone
        >>> lines = ical_build_vtimezone(
        ...     "Europe/Amsterdam", datetime(2026, 6, 1, tzinfo=timezone.utc)
        ... )
        >>> lines[:2], lines[-1]
        (['BEGIN:VTIMEZONE', 'TZID:Europe/Amsterdam'], 'END:VTIMEZONE')
    """
    zone = ZoneInfo(tzid)
    end = end or start
    first_window = (_year_start(start.year - 1), _year_start(end.year + 1))
    cap = _year_start(start.year + 1 + MAX_VTIMEZONE_SPAN_YEARS)
    end_window_start = _year_start(end.year - 1)
    windows = [first_window]
    if end_window_start > cap:
        windows = [(first_window[0], cap), (end_window_start, first_window[1])]
    lines = ["BEGIN:VTIMEZONE", f"TZID:{tzid}"]
    for window_start, window_end in windows:
        lines += _observances(zone, window_start, window_end)
    lines.append("END:VTIMEZONE")
    return lines


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "MAX_VTIMEZONE_SPAN_YEARS",
    "ical_build_vtimezone",
]
