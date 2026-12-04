# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Parse Authorization
========================

Split an ``Authorization`` header into its scheme and credentials.

Examples
--------
>>> from rite.net.http import http_parse_authorization
>>> http_parse_authorization("Bearer abc.def")
('bearer', 'abc.def')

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


def http_parse_authorization(header: Any) -> tuple[str, str]:
    """
    Return ``(scheme, credentials)`` of an ``Authorization`` header.

    The scheme is lower-cased (schemes are case-insensitive); the
    credentials are stripped and otherwise kept as sent. Any whitespace
    separates the two. A missing or blank header, or a scheme without
    credentials, gives ``("", "")``.

    Args:
        header: The header value (``None`` and non-text give empty parts;
            bytes are decoded as Latin-1).

    Returns:
        The lower-case scheme and the credentials.

    Example:
        >>> http_parse_authorization("Basic  dXNlcjpwYXNz ")
        ('basic', 'dXNlcjpwYXNz')
        >>> http_parse_authorization("Bearer")
        ('', '')
        >>> http_parse_authorization(None)
        ('', '')
    """
    if isinstance(header, (bytes, bytearray)):
        header = bytes(header).decode("latin-1")
    if not isinstance(header, str):
        return "", ""
    parts = header.strip().split(None, 1)
    if len(parts) != 2:
        return "", ""
    # Both parts are non-empty: the header was stripped before the split.
    return parts[0].lower(), parts[1].strip()


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_parse_authorization"]
