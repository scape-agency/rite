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


def _is_control(char: str) -> bool:
    """
    Tell whether ``char`` is white space or an ASCII control character.

    Args:
        char: One character.

    Returns:
        ``True`` for white space and the ASCII control codes 0-31 and 127.
    """
    return char.isspace() or ord(char) < 32 or ord(char) == 127


def url_hostname(value: Any, *, strip_www: bool = False) -> str:
    r"""
    Return the lower-case host of a URL or of a bare host, or ``""``.

    Accepts ``https://Example.org/x``, ``//example.org``,
    ``example.org:8080/path`` and ``[2001:db8::1]:443``; drops the scheme,
    user information, port, path, query and surrounding dots. An IPv6
    literal comes back without brackets. A host with whitespace, control
    characters or backslashes, or longer than 253 characters, is none;
    that includes tab, CR and LF, which ``urlsplit`` would silently drop.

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
        >>> url_hostname("example.com\r\nQUIT")
        ''
    """
    if not isinstance(value, str):
        return ""
    text = value.strip()
    if not text:
        return ""
    if "://" not in text and not text.startswith("//"):
        text = f"//{text}"
    # urlsplit silently drops tab, CR and LF, so look at the raw authority
    # first: "example.com\r\nX" must be refused, not read as "example.comx".
    authority = text.partition("//")[2]
    for separator in "/?#":
        authority = authority.split(separator, 1)[0]
    if any(_is_control(char) for char in authority):
        return ""
    try:
        host = urlsplit(text).hostname or ""
    except ValueError:
        return ""
    host = host.strip(".").lower()
    if len(host) > _MAX_HOST_LENGTH or "\\" in host:
        return ""
    if strip_www and host.startswith("www."):
        host = host[4:]
    return host


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["url_hostname"]
