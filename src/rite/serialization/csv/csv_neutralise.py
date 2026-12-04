# =============================================================================
# Docstring
# =============================================================================

"""
CSV Neutralise Module
=====================

Stop spreadsheet formula injection: make a cell that starts like a
formula plain text.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: First characters that make a spreadsheet read a cell as a formula.
CSV_FORMULA_PREFIXES: tuple[str, ...] = ("=", "+", "-", "@", "\t", "\r")

_NUMBER = re.compile(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?")

# =============================================================================
# Functions
# =============================================================================


def csv_neutralise(value: Any, *, keep_number_strings: bool = False) -> Any:
    r"""
    Return a cell value a spreadsheet will not run as a formula.

    Text starting with ``= + - @``, a tab or a carriage return gets a
    leading apostrophe. Numbers (``int``, ``float``, ``Decimal``; not
    ``bool``) stay numbers, so ``-5`` stays ``-5``; ``None`` becomes
    ``""``; anything else becomes ``str(value)`` first.

    Args:
        value: The cell value.
        keep_number_strings: Leave text that is just a number (``"-12"``,
            ``"+3.5"``, ``"-1e6"``) alone too.

    Returns:
        The safe cell value.

    Examples:
        >>> csv_neutralise("=HYPERLINK(\"http://x\")")
        '\'=HYPERLINK("http://x")'
        >>> csv_neutralise(-5)
        -5
        >>> csv_neutralise("-5")
        "'-5"
        >>> csv_neutralise("-5", keep_number_strings=True)
        '-5'

    """
    if value is None:
        return ""
    if isinstance(value, (int, float, Decimal)) and not isinstance(
        value,
        bool,
    ):
        return value
    text = str(value)
    if not text.startswith(CSV_FORMULA_PREFIXES):
        return text
    if keep_number_strings and _NUMBER.fullmatch(text):
        return text
    return "'" + text


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "CSV_FORMULA_PREFIXES",
    "csv_neutralise",
]
