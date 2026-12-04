# =============================================================================
# Docstring
# =============================================================================

"""
Data URL Encode Module
======================

Build a base64 ``data:`` URL (RFC 2397) from bytes.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import base64

# =============================================================================
# Functions
# =============================================================================


def formats_data_url_encode(
    data: bytes | bytearray | memoryview,
    mime: str | None = None,
    *,
    default_mime: str = "application/octet-stream",
) -> str:
    r"""
    Return ``data`` as a ``data:<mime>;base64,<payload>`` URL.

    Without ``mime`` the type is sniffed from the content
    (:func:`rite.filesystem.mimetype.mimetype_sniff`), else
    ``default_mime``.

    Args:
        data: The bytes.
        mime: The MIME type; parameters such as ``;charset=utf-8`` are kept.
        default_mime: The type when ``mime`` is not given and sniffing
            finds nothing.

    Returns:
        The data URL.

    Raises:
        ValueError: If ``mime`` contains a comma, a control character or
            whitespace other than a space after ``;``.

    Examples:
        >>> formats_data_url_encode(b"hi", "text/plain")
        'data:text/plain;base64,aGk='
        >>> formats_data_url_encode(b"\x89PNG\r\n\x1a\n")[:22]
        'data:image/png;base64,'

    """
    if mime is None:
        # pylint: disable=import-outside-toplevel
        # Import | Local Modules
        from rite.filesystem.mimetype.mimetype_sniff import mimetype_sniff

        mime = mimetype_sniff(data) or default_mime
    mime = mime.strip()
    if "," in mime or any(ord(char) < 0x21 and char != " " for char in mime):
        raise ValueError(f"invalid MIME type for a data URL: {mime!r}")
    payload = base64.b64encode(bytes(data)).decode("ascii")
    return f"data:{mime};base64,{payload}"


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "formats_data_url_encode",
]
