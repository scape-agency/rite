# =============================================================================
# Docstring
# =============================================================================

"""
Strip Unprintable
=================

Drop the characters that are not printable from a text.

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


def strip_unprintable(value: Any, limit: int | None = None) -> str:
    r"""
    Return ``value`` without unprintable characters, stripped.

    A character stays when ``str.isprintable`` says so: letters,
    marks, numbers, punctuation, symbols and the ASCII space. Control
    characters (line breaks and tabs too), format characters (zero
    width, bidi controls), surrogates, private-use and unassigned code
    points and white space other than the ASCII space are dropped,
    not replaced (see ``one_line(controls=True)`` to turn them into
    spaces). The result is stripped, then cut at ``limit``
    characters. For untrusted one-line values bound for logs, headers
    or tables (a ``User-Agent``, a referrer, a file name).

    Args:
        value: The text (``None`` gives ``""``; others ``str()``).
        limit: The longest result (``None``: no limit; ``<= 0``
            gives ``""``).

    Returns:
        The printable text.

    Examples:
        >>> strip_unprintable("  Mozilla\x00/5.0​\r\n ")
        'Mozilla/5.0'
        >>> strip_unprintable("abcdef", limit=3)
        'abc'
    """
    if value is None:
        return ""
    text = "".join(char for char in str(value) if char.isprintable())
    text = text.strip()
    if limit is not None:
        text = text[: max(limit, 0)]
    return text


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["strip_unprintable"]
