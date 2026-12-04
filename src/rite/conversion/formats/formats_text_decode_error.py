# =============================================================================
# Docstring
# =============================================================================

"""
Text Decode Error Module
========================

The error raised when bytes cannot be read as text.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Literal

# =============================================================================
# Types
# =============================================================================

#: Why the bytes are not text.
TextDecodeReason = Literal["too_large", "binary", "utf16", "encoding"]

# =============================================================================
# Classes
# =============================================================================


class TextDecodeError(ValueError):
    """
    Raised when bytes cannot be read as text.

    ``reason`` says why, so a caller can word its own message:
    ``"too_large"`` (over the size limit), ``"binary"`` (NUL bytes, so not
    a text file), ``"utf16"`` (a UTF-16 or UTF-32 byte order mark, but
    invalid data) or ``"encoding"`` (none of the encodings fits).

    Attributes:
        reason: Why the bytes are not text.
    """

    def __init__(self, message: str, reason: TextDecodeReason) -> None:
        """
        Initialise the error.

        Args:
            message: The message.
            reason: Why the bytes are not text.
        """
        super().__init__(message)
        self.reason: TextDecodeReason = reason


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "TextDecodeError",
    "TextDecodeReason",
]
