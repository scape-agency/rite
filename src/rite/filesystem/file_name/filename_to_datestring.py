# =============================================================================
# Docstring
# =============================================================================

"""
Filename To Datestring Module
=============================

Find the date written in a file name.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .filename_date_regex import filename_date_regex

# =============================================================================
# Functions
# =============================================================================


def filename_to_datestring(
    filename: str,
    date_format: str = "%Y-%m-%d-%H%M%S",
    *,
    last: bool = True,
) -> str | None:
    """
    Return the date substring of ``filename`` written in ``date_format``.

    By default the last match wins: in a backup name the timestamp comes
    after database or host names, which may hold a date-like text
    themselves.

    Args:
        filename: The file name.
        date_format: The ``strftime`` format of the date (see
            :func:`filename_date_regex` for the directives).
        last: Return the last match (``False``: the first).

    Returns:
        The date substring, or ``None`` when there is none.

    Example:
        >>> filename_to_datestring("db-2020-01-01-000000-2024-05-01-101500.gz")
        '2024-05-01-101500'

    """
    matches = list(filename_date_regex(date_format).finditer(filename))
    if not matches:
        return None
    return matches[-1 if last else 0].group(1)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "filename_to_datestring",
]
