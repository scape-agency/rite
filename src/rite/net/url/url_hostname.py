# =============================================================================
# Docstring
# =============================================================================

"""
URL Hostname
============

The clean, lower-case host of a URL or a bare host name.

Examples
--------
>>> from rite.net.url import url_hostname
>>> url_hostname("https://www.Example.org:8443/x?y")
'www.example.org'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any
from urllib.parse import urlsplit

# =============================================================================
# Constants
# =============================================================================

#: The longest host name DNS allows.
_MAX_HOST_LENGTH: int = 253

# =============================================================================
# Functions
# =============================================================================


def url_hostname(value: Any, *, strip_www: bool = False) -> str:
    """
    Return the lower-case host of a URL or of a bare host, or ``""``.

    Accepts ``https://Example.org/x``, ``//example.org``,
    ``example.org:8080/path`` and ``[2001:db8::1]:443``; drops the scheme,
    user information, port, path, query and surrounding dots. An IPv6
    literal comes back without brackets. A host with whitespace, control
    characters or backslashes, or longer than 253 characters, is none.

    Args:
        value: A URL or a host (``None`` and non-text give ``""``).
        strip_www: Drop a leading ``www.``.

    Returns:
        The host, or ``""`` when there is none.

    Example:
        >>> url_hostname("Example.org")
        'example.org'
        >>> url_hostname("http://www.example.org/", strip_www=True)
        'example.org'
        >>> url_hostname("[2001:DB8::1]:443")
        '2001:db8::1'
        >>> url_hostname("http://[::1")
        ''
    """
    if not isinstance(value, str):
        return ""
    text = value.strip()
    if not text:
        return ""
    if "://" not in text and not text.startswith("//"):
        text = f"//{text}"
    try:
        host = urlsplit(text).hostname or ""
    except ValueError:
        return ""
    host = host.strip(".").lower()
    if (
        len(host) > _MAX_HOST_LENGTH
        or "\\" in host
        or any(
            char.isspace() or ord(char) < 32 or ord(char) == 127
            for char in host
        )
    ):
        return ""
    if strip_www and host.startswith("www."):
        host = host[4:]
    return host


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["url_hostname"]
