# =============================================================================
# Docstring
# =============================================================================

"""
Format ISO 8601
===============

Format datetime to ISO 8601 string.

Examples
--------
>>> from rite.temporal.formatting import format_iso8601
>>> from datetime import datetime, timezone
>>> format_iso8601(datetime(2024, 12, 27, tzinfo=timezone.utc))

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime
from typing import Literal, overload

# =============================================================================
# Types
# =============================================================================

#: The precisions ``datetime.isoformat`` takes.
TimeSpec = Literal[
    "auto", "hours", "minutes", "seconds", "milliseconds", "microseconds"
]

# =============================================================================
# Functions
# =============================================================================


@overload
def format_iso8601(
    dt: datetime, *, timespec: TimeSpec = ..., zulu: bool = ...
) -> str: ...


@overload
def format_iso8601(
    dt: None, *, timespec: TimeSpec = ..., zulu: bool = ...
) -> None: ...


def format_iso8601(
    dt: datetime | None,
    *,
    timespec: TimeSpec = "auto",
    zulu: bool = False,
) -> str | None:
    """
    Format datetime to ISO 8601 string, as it is.

    The time is written in its own timezone; a naive datetime stays
    without offset. For a UTC timestamp use :func:`format_iso8601_utc`,
    for an offset that is always present :func:`format_rfc3339`.

    Args:
        dt: Datetime object, or ``None``.
        timespec: Precision, as ``datetime.isoformat`` takes it.
        zulu: Write a ``+00:00`` offset as ``Z``, as JavaScript does.

    Returns:
        ISO 8601 formatted string, or ``None`` for ``None``.

    Examples:
        >>> from datetime import datetime, timezone
        >>> dt = datetime(2024, 12, 27, 15, 30, tzinfo=timezone.utc)
        >>> format_iso8601(dt)
        '2024-12-27T15:30:00+00:00'
        >>> format_iso8601(dt, zulu=True)
        '2024-12-27T15:30:00Z'
        >>> format_iso8601(datetime(2024, 12, 27, 15, 30), timespec="minutes")
        '2024-12-27T15:30'
        >>> format_iso8601(None) is None
        True
    """
    if dt is None:
        return None
    text = dt.isoformat(timespec=timespec)
    if zulu and text.endswith("+00:00"):
        return text[:-6] + "Z"
    return text


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["format_iso8601", "TimeSpec"]
