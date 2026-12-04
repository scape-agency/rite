# =============================================================================
# Docstring
# =============================================================================

"""
ISO Date Parser
===============

Read a ``YYYY-MM-DD`` date from untrusted input (a query string, a form),
optionally within bounds.

Examples
--------
>>> from rite.temporal.datetime import date_parse_iso
>>> date_parse_iso("2024-02-29")
datetime.date(2024, 2, 29)
>>> date_parse_iso("2023-02-29") is None
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date, datetime
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

_ISO_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")

# =============================================================================
# Functions
# =============================================================================


def date_parse_iso(
    value: Any,
    *,
    minimum: date | None = None,
    maximum: date | None = None,
) -> date | None:
    """
    Return the calendar date ``value`` holds, else ``None``.

    Text must be exactly ``YYYY-MM-DD`` in ASCII digits (surrounding
    whitespace is trimmed); the other forms ``date.fromisoformat``
    accepts since Python 3.11 (``20240101``, ``2024-W01-1``) are refused,
    so the result does not depend on the Python version. A ``datetime``
    gives its date, a ``date`` itself.

    Args:
        value: The input.
        minimum: Earliest accepted date (inclusive).
        maximum: Latest accepted date (inclusive).

    Returns:
        The date, or ``None`` when it is missing, malformed, not a real
        day, or outside ``minimum`` .. ``maximum``.

    Examples:
        >>> date_parse_iso(" 2024-01-31 ")
        datetime.date(2024, 1, 31)
        >>> date_parse_iso("2024-01-31", maximum=date(2023, 12, 31)) is None
        True
        >>> date_parse_iso("31-01-2024") is None
        True
    """
    day: date
    if isinstance(value, datetime):
        day = value.date()
    elif isinstance(value, date):
        day = value
    elif isinstance(value, str):
        text = value.strip()
        if not _ISO_DATE.fullmatch(text):
            return None
        try:
            day = date.fromisoformat(text)
        except ValueError:
            return None
    else:
        return None

    if minimum is not None and day < minimum:
        return None
    if maximum is not None and day > maximum:
        return None
    return day


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["date_parse_iso"]
