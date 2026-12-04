# =============================================================================
# Docstring
# =============================================================================

"""
Markdown Escaping
=================

Escape the characters Markdown reads as markup, so text shows as written.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re

# =============================================================================
# Constants
# =============================================================================

#: Inline markup: backslash, code, emphasis, links, HTML, tables, strike,
#: an underscore at a word edge and ``&`` before an entity.
_INLINE = re.compile(r"[\\`*\[\]<>|~]|(?<![^\W_])_|_(?![^\W_])|&(?=#?\w+;)")

#: A heading, quote, list or setext mark at the start of a line.
_LINE_START = re.compile(
    r"^([ \t]*)([#>+=-]|\d+(?=[.)](?:[ \t]|$)))", re.MULTILINE
)

# =============================================================================
# Functions
# =============================================================================


def markdown_escape(text: str) -> str:
    r"""
    Escape Markdown markup characters with one backslash each.

    Escaped: ``\`` (first, so existing backslashes stay literal),
    `````, ``*``, ``[``, ``]``, ``<``, ``>``, ``|``, ``~``, ``&`` before
    an entity, ``_`` at a word edge (not inside ``snake_case``), and at
    the start of a line ``#``, ``>``, ``-``, ``+``, ``=`` and the dot or
    parenthesis after a number (``1.``).

    Args:
        text: Text to escape.

    Returns:
        The text, safe to put in Markdown as literal text.

    Examples:
        >>> print(markdown_escape("# Not a heading"))
        \# Not a heading
        >>> print(markdown_escape("[not](link) and *stars*"))
        \[not\](link) and \*stars\*
        >>> print(markdown_escape("snake_case _em_"))
        snake_case \_em\_
        >>> print(markdown_escape("1. item"))
        1\. item
    """
    escaped = _INLINE.sub(lambda match: "\\" + match.group(0), text)

    def _line(match: re.Match[str]) -> str:
        indent, mark = match.group(1), match.group(2)
        if mark[0].isdigit():
            return indent + mark + "\\"
        return indent + "\\" + mark

    return _LINE_START.sub(_line, escaped)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["markdown_escape"]
