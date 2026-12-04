# =============================================================================
# Docstring
# =============================================================================

"""
ISO 8601 UTC Formatting
=======================

Write a moment as a UTC ISO 8601 timestamp ending in ``Z``.

Examples
--------
>>> from datetime import datetime, timezone
>>> from rite.temporal.formatting import format_iso8601_utc
>>> format_iso8601_utc(datetime(2024, 1, 15, 10, 30, tzinfo=timezone.utc))
'2024-01-15T10:30:00Z'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timezone
from typing import overload

# Import | Local Modules
from .format_iso8601 import TimeSpec

# =============================================================================
# Functions
# =============================================================================


@overload
def format_iso8601_utc(
    dt: datetime, *, timespec: TimeSpec = ..., zulu: bool = ...
) -> str: ...


@overload
def format_iso8601_utc(
    dt: None, *, timespec: TimeSpec = ..., zulu: bool = ...
) -> None: ...


def format_iso8601_utc(
    dt: datetime | None,
    *,
    timespec: TimeSpec = "auto",
    zulu: bool = True,
) -> str | None:
    """
    Return ``dt`` as an ISO 8601 timestamp in UTC.

    An aware datetime is converted to UTC; a naive one is read as UTC.
    The result ends in ``Z`` (as JavaScript's ``toISOString`` writes
    it), or in ``+00:00`` with ``zulu=False``.

    Args:
        dt: The moment, or ``None``.
        timespec: Precision, as ``datetime.isoformat`` takes it:
            ``"seconds"`` drops the fraction, ``"milliseconds"`` keeps
            three digits.
        zulu: End with ``Z`` rather than ``+00:00``.

    Returns:
        The timestamp, or ``None`` for ``None``.

    Examples:
        >>> from datetime import datetime, timedelta, timezone
        >>> cet = timezone(timedelta(hours=1))
        >>> format_iso8601_utc(datetime(2024, 1, 15, 11, 30, tzinfo=cet))
        '2024-01-15T10:30:00Z'
        >>> format_iso8601_utc(
        ...     datetime(2024, 1, 15, 10, 30, 0, 123456),
        ...     timespec="milliseconds",
        ... )
        '2024-01-15T10:30:00.123Z'
        >>> format_iso8601_utc(None) is None
        True
    """
    if dt is None:
        return None
    if dt.tzinfo is None or dt.utcoffset() is None:
        moment = dt.replace(tzinfo=timezone.utc)
    else:
        moment = dt.astimezone(timezone.utc)
    text = moment.isoformat(timespec=timespec)
    return text[:-6] + "Z" if zulu else text


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["format_iso8601_utc"]
