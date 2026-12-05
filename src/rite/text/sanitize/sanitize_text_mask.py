# =============================================================================
# Docstring
# =============================================================================

"""
Text Mask
=========

Mask a secret or personal value, keeping only its last characters.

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


def text_mask(value: Any, visible: int = 4, mask_char: str = "*") -> str:
    """
    Return ``value`` with all but its last ``visible`` characters masked.

    Each hidden character becomes ``mask_char``, so the length shows.
    When ``visible`` is zero or less, or the text is not longer than
    ``visible``, everything is masked (a short secret is not shown
    whole). ``None`` gives ``""``.

    Args:
        value: The text (``str()`` is taken).
        visible: How many trailing characters stay visible.
        mask_char: The masking character.

    Returns:
        The masked text.

    Examples:
        >>> text_mask("ghp_token123456")
        '***********3456'
        >>> text_mask("1234")
        '****'
        >>> text_mask("secret", visible=0, mask_char="#")
        '######'
    """
    if value is None:
        return ""
    text = str(value)
    if visible <= 0 or len(text) <= visible:
        return mask_char * len(text)
    return mask_char * (len(text) - visible) + text[-visible:]


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["text_mask"]
