# =============================================================================
# Docstring
# =============================================================================

"""
XLSX Column Letter Module
=========================

Write a zero-based column index as spreadsheet column letters.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .xlsx_error import XlsxError

# =============================================================================
# Functions
# =============================================================================


def xlsx_column_letter(index: int) -> str:
    """
    Return the column letters of a zero-based column index.

    The inverse of :func:`xlsx_column_index`. Indexes past ``XFD`` (the
    last column Excel has) are written too, for other spreadsheets.

    Args:
        index: The column, ``0`` for ``A``.

    Returns:
        The letters.

    Raises:
        XlsxError: (a ``ValueError``) For a negative index.

    Examples:
        >>> xlsx_column_letter(0)
        'A'
        >>> xlsx_column_letter(27)
        'AB'
        >>> xlsx_column_letter(16383)
        'XFD'
    """
    if index < 0:
        raise XlsxError(
            f"column index must not be negative, not {index}", "bad_reference"
        )
    letters = ""
    number = index + 1
    while number > 0:
        number, rest = divmod(number - 1, 26)
        letters = chr(ord("A") + rest) + letters
    return letters


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["xlsx_column_letter"]
