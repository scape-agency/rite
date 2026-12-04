# =============================================================================
# Docstring
# =============================================================================

"""
Text Wrapping
=============

Wrap text to a line width.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import textwrap

# =============================================================================
# Functions
# =============================================================================


def text_wrap(
    text: str,
    width: int = 70,
    *,
    break_long_words: bool = True,
    keep_paragraphs: bool = False,
) -> list[str]:
    r"""
    Wrap text to lines of at most ``width`` characters.

    By default the whole text is one paragraph (line breaks count as
    spaces), as ``textwrap.wrap`` does. With ``keep_paragraphs`` every
    input line is wrapped on its own and a blank input line stays an empty
    line. With ``break_long_words=False`` a word longer than ``width``
    stays whole on a line of its own (that line is then longer).

    Args:
        text: The text to wrap.
        width: The longest line; must be positive.
        break_long_words: Cut words longer than ``width``.
        keep_paragraphs: Keep the input's line breaks.

    Returns:
        The wrapped lines (``[]`` for blank text).

    Raises:
        ValueError: When ``width`` is not positive.

    Examples:
        >>> text_wrap("Hello World", 5)
        ['Hello', 'World']
        >>> text_wrap("A long sentence", 10)
        ['A long', 'sentence']
        >>> text_wrap("one\n\ntwo", 10, keep_paragraphs=True)
        ['one', '', 'two']
    """
    if width <= 0:
        raise ValueError(f"width must be positive, not {width}")
    wrapper = textwrap.TextWrapper(
        width=width,
        break_long_words=break_long_words,
    )
    if not keep_paragraphs:
        return wrapper.wrap(text)
    if not text.strip():
        return []
    lines: list[str] = []
    for line in text.splitlines():
        lines.extend(wrapper.wrap(line) or [""])
    return lines


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["text_wrap"]
