# =============================================================================
# Docstring
# =============================================================================

"""
Date Parser
===========

Read a date written in one of several common notations (ISO, day first
with ``-``, ``/`` or ``.``, compact ``YYYYMMDD``), as found in spreadsheet
cells and exported files.

Examples
--------
>>> from rite.temporal.datetime import date_parse
>>> date_parse("31-01-2026")
datetime.date(2026, 1, 31)
>>> date_parse("2026-01-31T10:00:00")
datetime.date(2026, 1, 31)

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Sequence
from datetime import date, datetime
import enum
from typing import Any, overload, TypeVar

# =============================================================================
# Types
# =============================================================================

_D = TypeVar("_D")


class _Missing(enum.Enum):
    """No default given."""

    MISSING = enum.auto()


# =============================================================================
# Constants
# =============================================================================

#: The formats tried in turn (``strptime`` directives).
DATE_FORMATS: tuple[str, ...] = (
    "%Y-%m-%d",
    "%d-%m-%Y",
    "%d/%m/%Y",
    "%d.%m.%Y",
    "%Y%m%d",
)

# =============================================================================
# Functions
# =============================================================================


def _parse(value: Any, formats: Sequence[str]) -> date:
    """Return the date in ``value``; raise ``ValueError`` when none."""
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    text = str(value).strip()
    if "T" in text and len(text) > 10:
        text = text.split("T", 1)[0]
    elif " " in text and len(text) > 10:
        text = text.split(" ", 1)[0]
    for pattern in formats:
        try:
            return datetime.strptime(text, pattern).date()
        except ValueError:
            continue
    raise ValueError(f"Cannot parse date: {value!r}")


@overload
def date_parse(value: Any, *, formats: Sequence[str] = ...) -> date: ...


@overload
def date_parse(
    value: Any,
    *,
    formats: Sequence[str] = ...,
    default: _D,
) -> date | _D: ...


def date_parse(
    value: Any,
    *,
    formats: Sequence[str] = DATE_FORMATS,
    default: Any = _Missing.MISSING,
) -> Any:
    """
    Return the date ``value`` holds, trying ``formats`` in turn.

    A ``datetime`` gives its date, a ``date`` itself. Anything else is
    read as text (``str()``, trimmed). Text longer than ten characters
    loses a time part after a ``T`` or a space first
    (``"2026-01-31T10:00"``, ``"31-01-2026 10:00"``). The default formats
    are :data:`DATE_FORMATS`: ``YYYY-MM-DD``, ``DD-MM-YYYY``,
    ``DD/MM/YYYY``, ``DD.MM.YYYY`` and ``YYYYMMDD``; day first, so
    ``01/02/2026`` is 1 February. ``strptime`` reads them, so single
    digits (``1-2-2026``) pass too.

    Args:
        value: The date.
        formats: ``strptime`` formats tried in order.
        default: Returned instead of raising for a value that is no date.

    Returns:
        The date, or ``default``.

    Raises:
        ValueError: For a value that is no date (empty text included) when
            no ``default`` is given.

    Examples:
        >>> date_parse("31.01.2026")
        datetime.date(2026, 1, 31)
        >>> date_parse("20260131")
        datetime.date(2026, 1, 31)
        >>> date_parse("01/31/2026", formats=("%m/%d/%Y",))
        datetime.date(2026, 1, 31)
        >>> date_parse("31-13-2026", default=None) is None
        True
    """
    try:
        return _parse(value, formats)
    except ValueError:
        if default is not _Missing.MISSING:
            return default
        raise


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["DATE_FORMATS", "date_parse"]
