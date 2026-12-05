# =============================================================================
# Docstring
# =============================================================================

"""
Datetime Parse Lenient Module
=============================

Read a date or date-time from whatever an import file holds: ISO 8601,
Unix timestamps, and the common written forms, as an aware UTC datetime.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import datetime
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: The written forms tried after ISO 8601, in order (day-first wins).
LENIENT_DATETIME_FORMATS: tuple[str, ...] = (
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%d %H:%M",
    "%Y/%m/%d",
    "%d-%m-%Y",
    "%d.%m.%Y",
    "%d/%m/%Y",
    "%m/%d/%Y",
    "%d %b %Y",
    "%d %B %Y",
    "%b %d, %Y",
    "%B %d, %Y",
)

#: Text read as "no date" (compared in lower case).
LENIENT_DATETIME_EMPTY: frozenset[str] = frozenset(
    {"none", "null", "never", "n/a", "-", "0"}
)

_UTC = datetime.timezone.utc

# =============================================================================
# Functions
# =============================================================================


def datetime_parse_lenient(
    value: Any,
    *,
    time_of_day: datetime.time = datetime.time(23, 59, 59),
) -> datetime.datetime | None:
    """
    Return ``value`` as an aware UTC datetime, or ``None``.

    Accepted, in order:

    - a ``datetime`` (a naive one is taken as UTC) or a ``date``;
    - an ``int`` or ``float`` as a Unix timestamp in seconds, or in
      milliseconds when above 10^11; text of nine or more digits
      likewise;
    - ISO 8601 (``2027-03-01``, ``2027-03-01T10:00:00Z``; a naive time is
      UTC, an offset is kept);
    - :data:`LENIENT_DATETIME_FORMATS`: ``2027/03/01``, ``01-03-2027``,
      ``01.03.2027``, ``01/03/2027`` (day first wins where both fit),
      ``03/31/2027``, ``1 Mar 2027``, ``March 1, 2027`` (English month
      names, as ``strptime`` reads them in the C locale).

    ``None``, ``bool``, blank text and :data:`LENIENT_DATETIME_EMPTY`
    (``"never"``, ``"n/a"``, ``"0"`` …) give ``None``, as does anything
    else.

    Args:
        value: The value.
        time_of_day: The time given to a value without one (a ``date``,
            ``2027-03-01``, ``01/03/2027`` …); by default 23:59:59, the
            end of that day ("valid through that day"); pass
            ``time(0, 0)`` for the start of the day.

    Returns:
        The aware datetime, or ``None``.

    Examples:
        >>> datetime_parse_lenient("2027-03-01T10:00:00Z")
        datetime.datetime(2027, 3, 1, 10, 0, tzinfo=datetime.timezone.utc)
        >>> datetime_parse_lenient("03/04/2027")
        datetime.datetime(2027, 4, 3, 23, 59, 59, tzinfo=datetime.timezone.utc)
        >>> datetime_parse_lenient(1_800_000_000_000).year
        2027
        >>> datetime_parse_lenient("never") is None
        True
    """
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, datetime.datetime):
        return value if value.tzinfo else value.replace(tzinfo=_UTC)
    if isinstance(value, datetime.date):
        return _at(value, time_of_day)
    if isinstance(value, (int, float)):
        return _from_timestamp(float(value))
    return _from_text(str(value).strip(), time_of_day)


def _from_text(
    text: str, time_of_day: datetime.time
) -> datetime.datetime | None:
    """Read stripped text: empty markers, timestamps, ISO, written forms."""
    if not text or text.lower() in LENIENT_DATETIME_EMPTY:
        return None
    if text.isdigit() and len(text) >= 9:
        try:
            return _from_timestamp(float(text))
        except ValueError:  # digits float() cannot read (superscripts)
            return None
    try:
        if len(text) == 10:
            return _at(datetime.date.fromisoformat(text), time_of_day)
        parsed = datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))
        return parsed if parsed.tzinfo else parsed.replace(tzinfo=_UTC)
    except ValueError:
        pass
    for fmt in LENIENT_DATETIME_FORMATS:
        try:
            parsed = datetime.datetime.strptime(text, fmt)
        except ValueError:
            continue
        if "%H" in fmt:
            return parsed.replace(tzinfo=_UTC)
        return _at(parsed.date(), time_of_day)
    return None


def _at(day: datetime.date, time_of_day: datetime.time) -> datetime.datetime:
    """``day`` at ``time_of_day`` in UTC."""
    return datetime.datetime.combine(day, time_of_day, tzinfo=_UTC)


def _from_timestamp(number: float) -> datetime.datetime | None:
    """A Unix timestamp in seconds (milliseconds above 10^11), or None."""
    if number > 1e11:
        number /= 1000
    try:
        return datetime.datetime.fromtimestamp(number, tz=_UTC)
    except (OverflowError, OSError, ValueError):
        return None


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "LENIENT_DATETIME_EMPTY",
    "LENIENT_DATETIME_FORMATS",
    "datetime_parse_lenient",
]
