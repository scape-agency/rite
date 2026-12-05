# =============================================================================
# Docstring
# =============================================================================

"""
Xlsx Column Index Module
========================

The zero-based column of a spreadsheet cell reference (``A1`` is 0,
``AB7`` is 27).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re

# Import | Local Modules
from .xlsx_error import XlsxError

# =============================================================================
# Constants
# =============================================================================

#: The number of columns a worksheet can have (``A`` to ``XFD``).
XLSX_MAX_COLUMNS: int = 16_384

_COLUMN = re.compile(r"\$?([A-Za-z]{1,3})(?![A-Za-z])")

# =============================================================================
# Functions
# =============================================================================


def xlsx_column_index(reference: str) -> int:
    """
    Return the zero-based column of a cell reference.

    The letters at the start count (``$`` and any case allowed); the row
    number after them is not checked.

    Args:
        reference: A cell reference (``"B3"``) or column (``"AB"``).

    Returns:
        The column, ``0`` for ``A``.

    Raises:
        XlsxError: (a ``ValueError``) When ``reference`` does not start
            with a column of ``A`` to ``XFD``.

    Examples:
        >>> xlsx_column_index("A1")
        0
        >>> xlsx_column_index("AB7")
        27
        >>> xlsx_column_index("XFD1048576")
        16383
    """
    match = _COLUMN.match(reference)
    if match is None:
        raise XlsxError(f"bad cell reference {reference!r}", "bad_reference")
    index = 0
    for char in match.group(1).upper():
        index = index * 26 + (ord(char) - ord("A") + 1)
    if index > XLSX_MAX_COLUMNS:
        raise XlsxError(f"bad cell reference {reference!r}", "bad_reference")
    return index - 1


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "XLSX_MAX_COLUMNS",
    "xlsx_column_index",
]
