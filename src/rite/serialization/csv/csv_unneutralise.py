# =============================================================================
# Docstring
# =============================================================================

"""
CSV Unneutralise Module
=======================

Undo :func:`csv_neutralise` on import: drop the apostrophe it put before
a formula character.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Local Modules
from .csv_neutralise import CSV_FORMULA_PREFIXES

# =============================================================================
# Functions
# =============================================================================


def csv_unneutralise(cell: Any, *, strip: bool = False) -> str:
    r"""
    Return the text of a cell written by :func:`csv_neutralise`.

    A leading apostrophe followed by a formula character (``= + - @``, a
    tab or a carriage return) is dropped; any other text, an apostrophe
    before anything else included, is kept as it is. ``None`` becomes
    ``""``; anything else becomes ``str(cell)`` first.

    Args:
        cell: The cell value as read.
        strip: Strip white space from both ends afterwards.

    Returns:
        The cell's text.

    Examples:
        >>> csv_unneutralise("'=SUM(A1:A3)")
        '=SUM(A1:A3)'
        >>> csv_unneutralise("'quoted")
        "'quoted"
        >>> csv_unneutralise(" '-5 ", strip=True)
        "'-5"
        >>> csv_unneutralise("'-5 ", strip=True)
        '-5'

    """
    text = "" if cell is None else str(cell)
    if text.startswith("'") and text[1:].startswith(CSV_FORMULA_PREFIXES):
        text = text[1:]
    return text.strip() if strip else text


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "csv_unneutralise",
]
