# =============================================================================
# Docstring
# =============================================================================

"""
Path Case Conversion
====================

Convert text to path/case format.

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


def to_path_case(text: str) -> str:
    """
    Convert text to path/case.

    The text is split into words (``split_words``: separators, case
    changes and acronym ends), which are lower-cased and joined with
    ``"/"``. Letters of every script are kept.

    Args:
        text: The text to convert.

    Returns:
        The text converted to path/case.

    Example:
        >>> to_path_case("Hello World")
        'hello/world'
        >>> to_path_case("helloWorld")
        'hello/world'
    """
    return "/".join(word.lower() for word in split_words(text))


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "to_path_case",
]
