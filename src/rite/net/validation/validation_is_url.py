# =============================================================================
# Docstring
# =============================================================================

"""
URL Validator
=============

Validate URL format.

Examples
--------
>>> from rite.net.validation import validation_is_url
>>> validation_is_url("https://example.com")
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import ipaddress
import re
from typing import Any
from urllib.parse import urlsplit

# =============================================================================
# Constants
# =============================================================================

#: One DNS label (letters, digits, inner hyphens; 1-63 characters).
_LABEL: re.Pattern[str] = re.compile(r"(?!-)[a-z0-9-]{1,63}(?<!-)")

#: A top-level domain: letters, or an IDNA (``xn--``) label.
_TLD: re.Pattern[str] = re.compile(r"[a-z]{2,63}|xn--[a-z0-9-]{1,59}")

# =============================================================================
# Functions
# =============================================================================


def _valid_host(host: str) -> bool:
    """
    Return whether ``host`` is a domain name, ``localhost`` or an IP.

    Args:
        host: The lower-case host from ``urlsplit`` (IPv6 without
            brackets).

    Returns:
        Whether the host is well formed.
    """
    if host == "localhost":
        return True
    try:
        ipaddress.ip_address(host)
    except ValueError:
        pass
    else:
        return True
    try:
        ascii_host = host.rstrip(".").encode("idna").decode("ascii")
    except UnicodeError:
        return False
    labels = ascii_host.split(".")
    if len(ascii_host) > 253 or len(labels) < 2:
        return False
    if not all(_LABEL.fullmatch(label) for label in labels):
        return False
    return _TLD.fullmatch(labels[-1]) is not None


def validation_is_url(
    url: Any,
    require_scheme: bool = True,
    *,
    require_https: bool = False,
) -> bool:
    r"""
    Validate an http(s) URL.

    The URL must be text without whitespace or control characters, use
    ``http`` or ``https`` (only ``https`` with ``require_https``), and have
    a well-formed host (a domain name with a letter TLD, ``localhost``,
    an IPv4 address or a bracketed IPv6 literal) and a valid port. User
    information is allowed; the path, query and fragment are not checked.

    Args:
        url: URL string to validate (non-text gives ``False``).
        require_scheme: Require ``http://`` or ``https://``. With
            ``False`` a bare ``example.com/path`` is checked as if it had
            ``http://`` (and ``https://`` with ``require_https``).
        require_https: Only ``https`` is valid.

    Returns:
        True if valid URL format.

    Examples:
        >>> validation_is_url("https://example.com")
        True
        >>> validation_is_url("http://[2001:db8::1]:8080/x")
        True
        >>> validation_is_url("not a url")
        False
        >>> validation_is_url("https://example.com\n")
        False
        >>> validation_is_url("http://example.com", require_https=True)
        False
        >>> validation_is_url("example.com", require_scheme=False)
        True

    Notes:
        Checks format, not existence. Not an SSRF check (see
        :func:`rite.net.url.url_check_outbound`).
    """
    if not isinstance(url, str) or not url:
        return False
    if any(
        char.isspace() or ord(char) < 32 or ord(char) == 127 for char in url
    ):
        return False
    if not require_scheme and "://" not in url:
        url = ("https://" if require_https else "http://") + url
    try:
        parts = urlsplit(url)
        host = parts.hostname or ""
        port = parts.port  # raises ValueError for a bad port
    except ValueError:
        return False
    if port == 0:
        return False
    schemes = ("https",) if require_https else ("http", "https")
    if parts.scheme.lower() not in schemes:
        return False
    if "\\" in parts.netloc or not host:
        return False
    return _valid_host(host)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["validation_is_url"]
