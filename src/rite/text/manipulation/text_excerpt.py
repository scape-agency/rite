# =============================================================================
# Docstring
# =============================================================================

"""
Text Excerpt
============

A one-line excerpt cut at a word, ending with an ellipsis.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Local Modules
from ..sanitize.sanitize_one_line import ELLIPSIS, one_line
from .text_truncate import text_truncate

# =============================================================================
# Functions
# =============================================================================


def text_excerpt(text: Any, limit: int, suffix: str = ELLIPSIS) -> str:
    """
    Return ``text`` on one line, at most ``limit`` characters, cut at a word.

    NUL characters are left out and every run of white space becomes one
    space (``one_line``). A longer text is cut at the last word that fits
    (mid-word only when that would keep less than half of ``limit``) and
    ends with ``suffix``. Also for titles.

    Args:
        text: The text (anything; ``str()`` is taken, ``None`` is ``""``).
        limit: The longest result, suffix included.
        suffix: What marks the cut (``"…"``).

    Returns:
        The excerpt.

    Example:
        >>> text_excerpt("The quick brown fox jumps", 12)
        'The quick…'
        >>> text_excerpt("short", 12)
        'short'
    """
    return text_truncate(one_line(text), limit, suffix, word_boundary=True)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["text_excerpt"]
