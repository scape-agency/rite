# =============================================================================
# Docstring
# =============================================================================

"""
Kebab Case Conversion
=====================

Convert text to kebab-case format.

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


def to_kebab_case(text: str) -> str:
    """
    Convert text to kebab-case.

    The text is split into words (``split_words``: separators, case
    changes and acronym ends), which are lower-cased and joined with
    ``"-"``. Letters of every script are kept.

    Args:
        text: The text to convert.

    Returns:
        The text converted to kebab-case.

    Example:
        >>> to_kebab_case("Hello World")
        'hello-world'
        >>> to_kebab_case("helloWorld")
        'hello-world'
        >>> to_kebab_case("getHTTPResponse")
        'get-http-response'
    """
    return "-".join(word.lower() for word in split_words(text))


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "to_kebab_case",
]
