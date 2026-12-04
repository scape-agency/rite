# =============================================================================
# Docstring
# =============================================================================

"""
Data URL Decode Module
======================

Parse a ``data:`` URL (RFC 2397) into its MIME type and bytes, with a size
limit and an optional type allowlist.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import base64
import binascii
from collections.abc import Collection
import re
from urllib.parse import unquote_to_bytes

# =============================================================================
# Constants
# =============================================================================

_WHITESPACE = re.compile(r"[ \t\r\n\f]+")
_MIME = re.compile(r"[A-Za-z0-9!#$&^_.+-]+/[A-Za-z0-9!#$&^_.+-]+")

# =============================================================================
# Functions
# =============================================================================


def formats_data_url_decode(
    url: str,
    *,
    max_bytes: int | None = None,
    allowed_types: Collection[str] | None = None,
) -> tuple[str, bytes] | None:
    r"""
    Return ``(mime, data)`` of a ``data:`` URL, or ``None``.

    The MIME type is lower-cased without parameters (``text/plain`` when
    the URL names none). A base64 payload must be valid base64 (ASCII
    whitespace is ignored, missing padding added); any other payload is
    percent-decoded. Fails closed: anything malformed, over
    ``max_bytes`` (checked before decoding too) or of a type not in
    ``allowed_types`` gives ``None``.

    Args:
        url: The URL.
        max_bytes: The largest decoded size accepted (``None``: no limit).
        allowed_types: Accepted MIME types, lower case (``None``: any).

    Returns:
        The MIME type and the bytes, or ``None``.

    Examples:
        >>> formats_data_url_decode("data:image/png;base64,iVBORw==")
        ('image/png', b'\x89PNG')
        >>> formats_data_url_decode("data:,hello%20world")
        ('text/plain', b'hello world')
        >>> formats_data_url_decode("data:image/png;base64,@@@") is None
        True

    """
    if not isinstance(url, str) or url[:5].lower() != "data:":
        return None
    head, sep, payload = url[5:].partition(",")
    if not sep or any(ord(char) < 0x20 or ord(char) == 0x7F for char in head):
        return None

    params = [part.strip() for part in head.split(";")]
    is_base64 = len(params) > 1 and params[-1].lower() == "base64"
    if is_base64:
        params.pop()
    mime = params[0].lower() if params[0] else "text/plain"
    if not _MIME.fullmatch(mime):
        return None
    if allowed_types is not None and mime not in allowed_types:
        return None

    if is_base64:
        text = _WHITESPACE.sub("", payload)
        if max_bytes is not None and len(text) * 3 // 4 > max_bytes + 2:
            return None
        if len(text) % 4 == 1:
            return None
        try:
            data = base64.b64decode(
                text + "=" * (-len(text) % 4), validate=True
            )
        except (binascii.Error, ValueError):
            return None
    else:
        if max_bytes is not None and len(payload) > 3 * max_bytes + 3:
            return None
        data = unquote_to_bytes(payload)

    if max_bytes is not None and len(data) > max_bytes:
        return None
    return mime, data


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "formats_data_url_decode",
]
