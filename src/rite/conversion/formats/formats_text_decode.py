# =============================================================================
# Docstring
# =============================================================================

"""
Text Decode Module
==================

Decode uploaded bytes as text: UTF-8 (with or without BOM), then legacy
encodings, never raising.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Sequence

# =============================================================================
# Functions
# =============================================================================


def formats_text_decode(
    content: bytes | bytearray | memoryview | str,
    encodings: Sequence[str] = ("utf-8-sig", "cp1252"),
    *,
    fallback: str = "utf-8",
) -> str:
    r"""
    Return ``content`` as text.

    Each encoding is tried strictly in turn (UTF-8 with or without a BOM,
    then Windows-1252 by default); when none fits, ``fallback`` decodes
    with replacement characters, so this never raises on bad bytes. Text
    is returned unchanged.

    Args:
        content: The bytes (or text).
        encodings: Encodings tried strictly, in order.
        fallback: The encoding used with ``errors="replace"`` at the end.

    Returns:
        The decoded text.

    Examples:
        >>> formats_text_decode(b"\xef\xbb\xbfcaf\xc3\xa9")
        'café'
        >>> formats_text_decode(b"caf\xe9")
        'café'

    """
    if isinstance(content, str):
        return content
    data = bytes(content)
    for encoding in encodings:
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    return data.decode(fallback, errors="replace")


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "formats_text_decode",
]
