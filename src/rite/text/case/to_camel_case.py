# =============================================================================
# Docstring
# =============================================================================

"""
Camel Case Conversion
=====================

Convert text to camelCase format.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .split_words import split_words

# =============================================================================
# Functions
# =============================================================================


def to_camel_case(text: str) -> str:
    """
    Convert text to camelCase.

    The text is split into words (``split_words``: separators, case
    changes and acronym ends, so camelCase input keeps its words), then
    the first word is lower-cased and the others capitalised (an acronym becomes ``Http``).
    Letters of every script are kept.

    Args:
        text: The text to convert.

    Returns:
        The text converted to camelCase.

    Example:
        >>> to_camel_case("hello world")
        'helloWorld'
        >>> to_camel_case("Hello World")
        'helloWorld'
        >>> to_camel_case("userID2Name")
        'userId2Name'
        >>> to_camel_case("getHTTPResponse")
        'getHttpResponse'
    """
    words = split_words(text)
    if not words:
        return ""
    return words[0].lower() + "".join(w.capitalize() for w in words[1:])


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "to_camel_case",
]
