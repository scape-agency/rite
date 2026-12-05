# =============================================================================
# Docstring
# =============================================================================

"""
One Line
========

Put a text on one line: NULs out, white space collapsed, optional limit;
optionally every control and separator character as a space.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any
import unicodedata

# Import | Local Modules
from .sanitize_strip_nul import NUL

# =============================================================================
# Constants
# =============================================================================

#: What a cut text ends with.
ELLIPSIS: str = "…"

# =============================================================================
# Functions
# =============================================================================


def one_line(
    value: Any,
    limit: int | None = None,
    *,
    controls: bool = False,
) -> str:
    r"""
    Return ``value`` on one line, at most ``limit`` characters.

    NUL characters are left out and every run of white space (line breaks
    too, which break mail headers) becomes one space; the ends are
    stripped. A longer text is cut at ``limit - 1`` characters and ends
    with an ellipsis (``…``), so the result never exceeds ``limit``.
    ``None`` gives ``""``; anything else is passed through ``str()``.

    With ``controls`` every character in a Unicode "other" or separator
    category (``C*``: controls, format characters such as zero-width
    spaces and bidi marks, surrogates, private use, unassigned; ``Z*``:
    spaces, line and paragraph separators) first becomes a space, NUL
    included, so nothing invisible or line-breaking is left.

    Args:
        value: The text (anything; ``str()`` is taken).
        limit: The longest result, or ``None`` for no limit.
        controls: Turn every ``C*`` and ``Z*`` character into a space.

    Returns:
        The text on one line.

    Example:
        >>> one_line("Re:\n  the  plan")
        'Re: the plan'
        >>> one_line("a long title", 6)
        'a lon…'
        >>> one_line(None)
        ''
        >>> one_line("a\u200bb\x85c", controls=True)
        'a b c'
    """
    text = "" if value is None else str(value)
    if controls:
        text = "".join(
            " " if unicodedata.category(char)[0] in "CZ" else char
            for char in text
        )
    line = " ".join(text.replace(NUL, "").split())
    if limit is None or len(line) <= limit:
        return line
    if limit <= 1:
        return ELLIPSIS[: max(limit, 0)]
    return line[: limit - 1].rstrip() + ELLIPSIS


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "ELLIPSIS",
    "one_line",
]
