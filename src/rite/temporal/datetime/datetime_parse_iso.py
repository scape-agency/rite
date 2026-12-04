# =============================================================================
# Docstring
# =============================================================================

"""
Lenient ISO Datetime Parser
===========================

Read an ISO 8601 text, a date, a datetime or epoch seconds as an aware
datetime, or ``None``.

Examples
--------
>>> from rite.temporal.datetime import datetime_parse_iso
>>> datetime_parse_iso("2024-01-15T10:30:00Z")
datetime.datetime(2024, 1, 15, 10, 30, tzinfo=datetime.timezone.utc)
>>> datetime_parse_iso("not a date") is None
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date, datetime, time, timezone
from typing import Any, Literal

# =============================================================================
# Constants
# =============================================================================

_EMPTY = frozenset({"", "none", "null"})

# =============================================================================
# Functions
# =============================================================================


def _read(value: Any) -> datetime | None:
    """Turn ``value`` into a datetime (naive or aware), or ``None``."""
    if isinstance(value, datetime):
        return value
    if isinstance(value, date):
        return datetime.combine(value, time())
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        try:
            return datetime.fromtimestamp(value, tz=timezone.utc)
        except (ValueError, OverflowError, OSError):
            return None
    if isinstance(value, str):
        text = value.strip()
        if text.lower() in _EMPTY:
            return None
        if text[-1] == "z":  # RFC 3339 allows a lowercase "z"
            text = text[:-1] + "Z"
        try:
            return datetime.fromisoformat(text)
        except ValueError:
            return None
    return None


def datetime_parse_iso(
    value: Any,
    *,
    naive: Literal["utc", "keep", "none"] = "utc",
    to_utc: bool = True,
) -> datetime | None:
    """
    Read a moment from untrusted input; ``None`` when there is none.

    Accepts:

    - ISO 8601 text as ``datetime.fromisoformat`` reads it (``Z`` or
      ``z`` for UTC, ``+00`` or ``+05:30`` offsets, a space instead of
      ``T``, a bare date); ``""``, ``"none"`` and ``"null"`` are
      missing.
    - a ``datetime``; a ``date`` (midnight).
    - an ``int`` or ``float``: seconds since the epoch, always UTC.

    Booleans, other types, unparsable text and out-of-range numbers give
    ``None``.

    Args:
        value: The input.
        naive: What to do with a moment without a timezone: ``"utc"``
            (read it as UTC), ``"keep"`` (return it naive) or ``"none"``
            (refuse it, return ``None``).
        to_utc: Convert an aware result to UTC; with ``False`` it keeps
            the offset it was written with (the same instant).

    Returns:
        The datetime, or ``None``.

    Raises:
        ValueError: For an unknown ``naive`` mode.

    Examples:
        >>> datetime_parse_iso("2024-01-15 10:30+02:00")
        datetime.datetime(2024, 1, 15, 8, 30, tzinfo=datetime.timezone.utc)
        >>> datetime_parse_iso(0)
        datetime.datetime(1970, 1, 1, 0, 0, tzinfo=datetime.timezone.utc)
        >>> datetime_parse_iso("2024-01-15T10:30", naive="keep")
        datetime.datetime(2024, 1, 15, 10, 30)
        >>> datetime_parse_iso("2024-01-15T10:30", naive="none") is None
        True
    """
    if naive not in ("utc", "keep", "none"):
        raise ValueError(
            f"naive must be 'utc', 'keep' or 'none', not {naive!r}"
        )

    moment = _read(value)
    if moment is None:
        return None

    if moment.tzinfo is None or moment.utcoffset() is None:
        if naive == "keep":
            return moment.replace(tzinfo=None)
        if naive == "none":
            return None
        return moment.replace(tzinfo=timezone.utc)

    if to_utc:
        try:
            return moment.astimezone(timezone.utc)
        except OverflowError:  # 0001-01-01T00:00+01:00 has no UTC moment
            return None
    return moment


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["datetime_parse_iso"]
