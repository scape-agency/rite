# =============================================================================
# Docstring
# =============================================================================

"""
Text Truncate Middle
====================

Shorten a text by cutting out its middle.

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


def text_truncate_middle(
    text: Any,
    max_length: int,
    ellipsis: str = "...",
) -> str:
    """
    Return ``text`` cut in the middle to at most ``max_length`` characters.

    Both ends stay, joined by ``ellipsis``: handy for paths, URLs and
    file names, where the start and the extension both matter. The
    head gets the shorter half when the room is odd. A text that
    fits is returned as it is; when ``max_length`` leaves no room for
    a character on both sides of the ellipsis, the text is cut at
    the end instead, so the result is never longer than
    ``max_length``.

    Args:
        text: The text; ``None`` gives ``""``, anything else ``str()``.
        max_length: The longest result, ellipsis included; ``<= 0``
            gives ``""``.
        ellipsis: What marks the cut.

    Returns:
        The text, shortened when needed.

    Examples:
        >>> text_truncate_middle("HelloBeautifulWorld", 10)
        'Hel...orld'
        >>> text_truncate_middle("short", 20)
        'short'
        >>> text_truncate_middle("abcdef", 4)
        'abcd'
    """
    value = "" if text is None else str(text)
    if len(value) <= max_length:
        return value
    if max_length <= 0:
        return ""
    room = max_length - len(ellipsis)
    if room < 2:
        return value[:max_length]
    head = room // 2
    tail = room - head
    return value[:head] + ellipsis + value[len(value) - tail :]


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["text_truncate_middle"]
