# =============================================================================
# Docstring
# =============================================================================

"""
Text Decode Module
==================

Decode uploaded bytes as text: a UTF-16 or UTF-32 byte order mark is
honoured, then UTF-8 (with or without BOM) and legacy encodings are tried.
By default it never raises; with ``strict=True`` it refuses binary data
and bytes no encoding fits.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import codecs
from collections.abc import Sequence

# Import | Local Modules
from .formats_text_decode_error import TextDecodeError

# =============================================================================
# Constants
# =============================================================================

#: Byte order marks and their codecs; UTF-32 first, as its little-endian
#: mark starts with the UTF-16 one.
_UNICODE_BOMS: tuple[tuple[bytes, str], ...] = (
    (codecs.BOM_UTF32_LE, "utf-32"),
    (codecs.BOM_UTF32_BE, "utf-32"),
    (codecs.BOM_UTF16_LE, "utf-16"),
    (codecs.BOM_UTF16_BE, "utf-16"),
)

# =============================================================================
# Functions
# =============================================================================


def _unicode_bom(data: bytes) -> str | None:
    """Return the codec a UTF-16/UTF-32 byte order mark names, or None."""
    for bom, codec in _UNICODE_BOMS:
        if data.startswith(bom):
            return codec
    return None


def formats_text_decode(
    content: bytes | bytearray | memoryview | str,
    encodings: Sequence[str] = ("utf-8-sig", "cp1252"),
    *,
    fallback: str = "utf-8",
    strict: bool = False,
    max_size: int | None = None,
) -> str:
    r"""
    Return ``content`` as text.

    Bytes that start with a UTF-16 or UTF-32 byte order mark are decoded
    with that codec (the mark is dropped). Otherwise each encoding is
    tried strictly in turn (UTF-8 with or without a BOM, then
    Windows-1252 by default); when none fits, ``fallback`` decodes with
    replacement characters, so by default this never raises on bad bytes.
    Text is returned unchanged.

    With ``strict=True`` nothing is replaced: invalid UTF-16/UTF-32 data,
    bytes holding a NUL (a binary file, not text) and bytes no encoding
    fits raise :class:`TextDecodeError`, whose ``reason`` says which.

    Args:
        content: The bytes (or text).
        encodings: Encodings tried strictly, in order.
        fallback: The encoding used with ``errors="replace"`` at the end
            (not strict).
        strict: Raise instead of replacing, and refuse NUL bytes.
        max_size: The most bytes accepted (``None``: no limit); more
            raises :class:`TextDecodeError` also when not strict.

    Returns:
        The decoded text.

    Raises:
        TextDecodeError: (a ``ValueError``) when ``content`` is longer
            than ``max_size``, or (strict) is not text.

    Examples:
        >>> formats_text_decode(b"\xef\xbb\xbfcaf\xc3\xa9")
        'café'
        >>> formats_text_decode(b"caf\xe9")
        'café'
        >>> formats_text_decode("hé".encode("utf-16"))
        'hé'
        >>> try:
        ...     formats_text_decode(b"PK\x03\x04\x00", strict=True)
        ... except ValueError as error:
        ...     error.reason
        'binary'

    """
    if isinstance(content, str):
        return content
    data = bytes(content)
    if max_size is not None and len(data) > max_size:
        raise TextDecodeError(
            f"text is larger than {max_size} bytes", "too_large"
        )
    codec = _unicode_bom(data)
    if codec is not None:
        try:
            return data.decode(codec)
        except UnicodeDecodeError as error:
            if strict:
                raise TextDecodeError(
                    f"invalid {codec.upper()} text", "utf16"
                ) from error
            return data.decode(codec, errors="replace")
    if strict and b"\x00" in data:
        raise TextDecodeError("binary data (NUL bytes), not text", "binary")
    for encoding in encodings:
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    if strict:
        raise TextDecodeError(
            f"text is not in any of the encodings {', '.join(encodings)}",
            "encoding",
        )
    return data.decode(fallback, errors="replace")


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "formats_text_decode",
]
