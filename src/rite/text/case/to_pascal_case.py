# =============================================================================
# Docstring
# =============================================================================

"""
Pascal Case Conversion
======================

Convert text to PascalCase format.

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


def to_pascal_case(text: str) -> str:
    """
    Convert text to PascalCase.

    The text is split into words (``split_words``: separators, case
    changes and acronym ends, so camelCase input keeps its words), then
    every word is capitalised (an acronym becomes ``Http``).
    Letters of every script are kept.

    Args:
        text: The text to convert.

    Returns:
        The text converted to PascalCase.

    Example:
        >>> to_pascal_case("hello world")
        'HelloWorld'
        >>> to_pascal_case("hello_world")
        'HelloWorld'
        >>> to_pascal_case("getHTTPResponse")
        'GetHttpResponse'
    """
    return "".join(word.capitalize() for word in split_words(text))


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "to_pascal_case",
]
