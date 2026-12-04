# =============================================================================
# Docstring
# =============================================================================

"""
Filename To Date Module
=======================

Parse the date written in a file name into a ``datetime``.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime

# Import | Local Modules
from .filename_date_regex import filename_date_regex

# =============================================================================
# Functions
# =============================================================================


def filename_to_date(
    filename: str,
    date_format: str = "%Y-%m-%d-%H%M%S",
    *,
    last: bool = True,
    default: datetime | None = None,
    naive: bool = False,
) -> datetime | None:
    """
    Return the date written in ``filename`` as a ``datetime``.

    Matches are tried from the last (or first) on; a match that is not a
    real date (month 13) is skipped.

    Args:
        filename: The file name.
        date_format: The ``strftime`` format of the date.
        last: Prefer the last match (``False``: the first).
        default: Returned when no date parses.
        naive: Convert an aware result (``%z``/``%Z``) to naive local time,
            so it compares with naive values.

    Returns:
        The parsed ``datetime``, or ``default``.

    Example:
        >>> filename_to_date("backup-2024-05-01.gz", "%Y-%m-%d")
        datetime.datetime(2024, 5, 1, 0, 0)

    """
    matches = list(filename_date_regex(date_format).finditer(filename))
    if last:
        matches.reverse()
    for match in matches:
        try:
            parsed = datetime.strptime(match.group(1), date_format)
        except ValueError:
            continue
        if naive and parsed.tzinfo is not None:
            parsed = parsed.astimezone().replace(tzinfo=None)
        return parsed
    return default


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "filename_to_date",
]
