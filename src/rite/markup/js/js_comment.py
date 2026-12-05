# =============================================================================
# Docstring
# =============================================================================

"""
JS Comment
==========

Put a text on one line for a JavaScript ``//`` comment, so nothing in
it can end the comment and run as code.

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

# Line terminators (LF, CR, U+2028, U+2029) end a // comment; the other
# C0/C1 controls go too (some hosts read them as line breaks), as do
# lone surrogates, which cannot be written as UTF-8.
_BREAKS = re.compile("[\x00-\x1f\x7f-\x9f\u2028\u2029\ud800-\udfff]+")

# =============================================================================
# Functions
# =============================================================================


def js_comment(text: str) -> str:
    r"""
    Return ``text`` on one line, safe after ``//`` in JavaScript.

    Every run of line terminators (LF, CR, U+2028, U+2029), other C0 and
    C1 control characters (NEL, VT, FF …) and lone surrogates becomes one
    space; the ends are stripped. Write the ``//`` yourself.

    Args:
        text: The text.

    Returns:
        The text on one line.

    Examples:
        >>> js_comment("line one\nalert(1)")
        'line one alert(1)'
        >>> js_comment(" a\x85\u2028b ")
        'a b'
    """
    return _BREAKS.sub(" ", text).strip()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["js_comment"]
