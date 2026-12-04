# =============================================================================
# Docstring
# =============================================================================

"""
URL Check Outbound
==================

Check an outbound URL against SSRF before requesting it.

Examples
--------
>>> from rite.net.url import url_check_outbound
>>> url_check_outbound("http://127.0.0.1/")
Traceback (most recent call last):
...
rite.net.ip.ip_unsafe_address_error.UnsafeAddressError: 127.0.0.1 resolves to a non-public address (127.0.0.1)

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable, Iterable
from typing import Any
from urllib.parse import urlsplit

# Import | Local Modules
from ..ip.ip_resolve_public import ip_resolve_public
from ..ip.ip_unsafe_address_error import UnsafeAddressError

# =============================================================================
# Constants
# =============================================================================

#: The schemes an outbound request may use.
ALLOWED_SCHEMES: frozenset[str] = frozenset({"http", "https"})

# =============================================================================
# Functions
# =============================================================================


def _host_set(hosts: Iterable[str] | str | None) -> frozenset[str] | None:
    """
    Return ``hosts`` lower-cased without blanks (``None`` stays ``None``).

    Args:
        hosts: Host names; a lone string is one name, not its characters.

    Returns:
        The set, or ``None``.
    """
    if hosts is None:
        return None
    if isinstance(hosts, str):
        hosts = (hosts,)
    return frozenset(
        h.strip().lower().rstrip(".") for h in hosts if h and h.strip()
    )


def url_check_outbound(
    url: Any,
    *,
    allowed_hosts: Iterable[str] | str | None = None,
    private_hosts: Iterable[str] | str | None = None,
    resolver: Callable[[str, int | None], Iterable[str]] | None = None,
) -> list[str]:
    """
    Check an outbound URL and return the addresses its host resolves to.

    The URL must be text without whitespace or control characters, use
    ``http`` or ``https``, carry no user information, have a host and a
    valid port, and its host must resolve to public addresses only (see
    :func:`rite.net.ip.ip_resolve_public`). Connect to one of the returned
    addresses instead of resolving the name again (DNS rebinding).

    Args:
        url: The absolute URL.
        allowed_hosts: When given, the only hosts allowed (exact names,
            case-insensitive; ``None`` allows every public host).
        private_hosts: Hosts you run yourself that may resolve to private
            or loopback addresses (exact names; they count as allowed).
            Never fill this from request data.
        resolver: ``resolver(host, port)`` returns the addresses; defaults
            to ``socket.getaddrinfo``.

    Returns:
        The distinct allowed addresses, in resolver order.

    Raises:
        UnsafeAddressError: The URL is malformed or not text, its scheme is
            not http(s), it carries user information, it has no host or a
            bad port, the host is not allowed, does not resolve, or any
            address is not public.

    Example:
        >>> url_check_outbound("file:///etc/passwd")
        Traceback (most recent call last):
        ...
        rite.net.ip.ip_unsafe_address_error.UnsafeAddressError: only http and https are allowed, not 'file'
        >>> url_check_outbound("https://93.184.216.34/x")
        ['93.184.216.34']
    """
    if not isinstance(url, str) or not url:
        raise UnsafeAddressError("the URL is not text")
    if any(
        char.isspace() or ord(char) < 32 or ord(char) == 127 for char in url
    ):
        raise UnsafeAddressError(
            "the URL holds whitespace or control characters"
        )
    try:
        parts = urlsplit(url)
        hostname = (parts.hostname or "").rstrip(".")
        port = parts.port  # raises ValueError for a bad port
    except ValueError as error:
        raise UnsafeAddressError("the URL is malformed") from error
    scheme = parts.scheme.lower()
    if scheme not in ALLOWED_SCHEMES:
        raise UnsafeAddressError(
            f"only http and https are allowed, not {scheme or 'none'!r}"
        )
    if "@" in parts.netloc or "\\" in parts.netloc:
        raise UnsafeAddressError("the URL carries user information")
    if not hostname:
        raise UnsafeAddressError("the URL has no host")
    private = _host_set(private_hosts) or frozenset()
    allowed = _host_set(allowed_hosts)
    if (
        hostname not in private
        and allowed is not None
        and hostname not in allowed
    ):
        raise UnsafeAddressError(f"the host {hostname!r} is not allowed")
    if port is None:
        port = 443 if scheme == "https" else 80
    return ip_resolve_public(
        hostname,
        port,
        resolver=resolver,
        allow_private=hostname in private,
    )


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["ALLOWED_SCHEMES", "url_check_outbound"]
