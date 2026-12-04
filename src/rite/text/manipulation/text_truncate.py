# =============================================================================
# Docstring
# =============================================================================

"""
Text Truncation
===============

Truncate text to a maximum length, the suffix included.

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


def text_truncate(
    text: Any,
    max_length: int,
    suffix: str = "...",
    *,
    word_boundary: bool = False,
) -> str:
    """
    Truncate text to at most ``max_length`` characters, suffix included.

    A text that fits is returned as it is. A longer one is cut so that the
    cut text plus ``suffix`` fits; white space before the suffix is
    dropped. When ``max_length`` leaves no room for any text the result is
    ``suffix[:max_length]``, so the result is never longer than
    ``max_length``. With ``word_boundary`` the cut moves back to the last
    space when that keeps more than half of ``max_length`` (a long word is
    cut mid-word instead).

    Args:
        text: The text; ``None`` gives ``""``, anything else ``str()``.
        max_length: The longest result (suffix included); ``<= 0``
            gives ``""``.
        suffix: What marks the cut (``"..."``; ``"…"`` or ``""`` are
            common).
        word_boundary: Cut at the last space that fits.

    Returns:
        The text, truncated when needed.

    Examples:
        >>> text_truncate("Hello World", 8)
        'Hello...'
        >>> text_truncate("Hi", 10)
        'Hi'
        >>> text_truncate("hello world", 2)
        '..'
        >>> text_truncate("The quick brown fox", 14, word_boundary=True)
        'The quick...'
    """
    value = "" if text is None else str(text)
    if len(value) <= max_length:
        return value
    if max_length <= 0:
        return ""
    room = max_length - len(suffix)
    if room <= 0:
        return suffix[:max_length]
    head = value[:room]
    if word_boundary and not value[room].isspace():
        space = max(head.rfind(" "), head.rfind("\n"), head.rfind("\t"))
        if space > max_length // 2:
            head = head[:space]
    return head.rstrip() + suffix


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["text_truncate"]
