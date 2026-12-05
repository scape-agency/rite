# =============================================================================
# Docstring
# =============================================================================

"""
PDF Escape Text
===============

Escape a text for a PDF literal string ``( ... )``.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def pdf_escape_text(text: Any, replacement: str = "?") -> str:
    r"""
    Return ``text`` escaped for a PDF literal string.

    ``(``, ``)`` and ``\`` get a backslash. Only printable ASCII is
    kept: the standard 14 fonts with their default encoding cannot
    show anything else, and a raw line break or control character
    would change the string, so every other character (non-ASCII,
    controls, DEL) becomes ``replacement``. The parentheses around
    the literal are not added.

    Args:
        text: The text (``None`` gives ``""``; others ``str()``).
        replacement: What stands in for a character that is not
            printable ASCII (``""`` drops it).

    Returns:
        The escaped text.

    Examples:
        >>> pdf_escape_text("Total (EUR) \\ 10")
        'Total \\(EUR\\) \\\\ 10'
        >>> pdf_escape_text("caf\u00e9\n")
        'caf??'
    """
    if text is None:
        return ""
    out: list[str] = []
    for char in str(text):
        if char in "()\\":
            out.append("\\" + char)
        elif " " <= char <= "~":
            out.append(char)
        else:
            out.append(replacement)
    return "".join(out)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["pdf_escape_text"]
