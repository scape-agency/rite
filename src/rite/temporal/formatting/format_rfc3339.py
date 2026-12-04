# =============================================================================
# Docstring
# =============================================================================

"""
Format RFC 3339
===============

Format datetime to RFC 3339 string.

Examples
--------
>>> from rite.temporal.formatting import format_rfc3339
>>> from datetime import datetime, timezone
>>> format_rfc3339(datetime(2024, 12, 27, tzinfo=timezone.utc))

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
def format_rfc3339(dt: datetime, *, timespec: TimeSpec = ...) -> str: ...


@overload
def format_rfc3339(dt: None, *, timespec: TimeSpec = ...) -> None: ...


def format_rfc3339(
    dt: datetime | None,
    *,
    timespec: TimeSpec = "auto",
) -> str | None:
    """
    Format datetime to RFC 3339 string.

    RFC 3339 requires an offset, so a naive datetime is read as UTC and
    written with ``+00:00``; an aware one keeps its own offset.

    Args:
        dt: Datetime object, or ``None``.
        timespec: Precision, as ``datetime.isoformat`` takes it;
            ``"hours"`` and ``"minutes"`` drop the seconds RFC 3339
            requires and are refused.

    Returns:
        RFC 3339 formatted string, or ``None`` for ``None``.

    Raises:
        ValueError: For ``timespec`` ``"hours"`` or ``"minutes"``.

    Examples:
        >>> from datetime import datetime, timezone
        >>> dt = datetime(2024, 12, 27, 15, 30, tzinfo=timezone.utc)
        >>> format_rfc3339(dt)
        '2024-12-27T15:30:00+00:00'
        >>> format_rfc3339(datetime(2024, 12, 27, 15, 30))
        '2024-12-27T15:30:00+00:00'
    """
    if dt is None:
        return None
    if timespec in ("hours", "minutes"):
        raise ValueError("RFC 3339 times need at least seconds")
    if dt.tzinfo is None or dt.utcoffset() is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.isoformat(timespec=timespec)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["format_rfc3339"]
