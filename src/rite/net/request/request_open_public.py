# =============================================================================
# Docstring
# =============================================================================

"""
Request Open Public
===================

An SSRF-safe HTTP request with the standard library: only public hosts,
the connection pinned to the vetted address, every redirect re-checked,
and the body size capped.

Examples
--------
>>> from rite.net.request import request_open_public
>>> response = request_open_public("https://example.org/")  # doctest: +SKIP
>>> response.status  # doctest: +SKIP
200

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable, Iterable, Mapping
import ssl
from typing import Any
from urllib.error import HTTPError
from urllib.parse import urljoin, urlsplit
from urllib.request import Request

# Import | Local Modules
from ..url.url_check_outbound import url_check_outbound
from ._request_pinned_opener import pinned_opener
from ._request_support import DEFAULT_MAX_BYTES, read_capped
from .request_response import RequestResponse

# =============================================================================
# Constants
# =============================================================================

#: The redirect statuses followed.
_REDIRECTS: frozenset[int] = frozenset({301, 302, 303, 307, 308})

#: Headers dropped when a redirect leaves the origin.
_CREDENTIAL_HEADERS: frozenset[str] = frozenset(
    {"authorization", "cookie", "proxy-authorization"}
)

#: Headers dropped when a redirect drops the body.
_BODY_HEADERS: frozenset[str] = frozenset(
    {"content-type", "content-length", "content-encoding"}
)

# =============================================================================
# Functions
# =============================================================================


def _origin(url: str) -> tuple[str, str, int | None]:
    """
    Return the ``(scheme, host, port)`` origin of a checked URL.

    Args:
        url: An http(s) URL that passed :func:`url_check_outbound`.

    Returns:
        The origin, with the default port filled in.
    """
    parts = urlsplit(url)
    scheme = parts.scheme.lower()
    port = parts.port or (443 if scheme == "https" else 80)
    return scheme, (parts.hostname or "").lower(), port


def request_open_public(
    url: str,
    *,
    method: str = "GET",
    data: bytes | str | None = None,
    headers: Mapping[str, str] | None = None,
    timeout: float = 30.0,
    max_bytes: int = DEFAULT_MAX_BYTES,
    max_redirects: int = 5,
    allowed_hosts: Iterable[str] | str | None = None,
    private_hosts: Iterable[str] | str | None = None,
    resolver: Callable[[str, int | None], Iterable[str]] | None = None,
    context: ssl.SSLContext | None = None,
) -> RequestResponse:
    """
    Request a URL from outside without letting it reach internal services.

    Each hop is checked with :func:`rite.net.url.url_check_outbound`
    (http(s) only, no user information, a host whose addresses are all
    public) and the socket opens to the vetted addresses in order (the
    first that accepts; each gets the full ``timeout``), so the name is not
    resolved again (DNS rebinding). TLS still verifies the host
    name. Environment proxies are not used. Redirects (up to
    ``max_redirects``) are re-checked before they are followed; one that
    leaves the origin drops ``Authorization``, ``Cookie`` and
    ``Proxy-Authorization``. 303 (and 301/302 for anything but ``HEAD``)
    continue as ``GET`` without a body; 307/308 keep method and body.

    Args:
        url: The absolute URL.
        method: The HTTP method.
        data: The body (text is UTF-8 encoded).
        headers: Request headers.
        timeout: Socket timeout in seconds, per hop.
        max_bytes: The largest body read; a larger one raises.
        max_redirects: Redirects followed; ``0`` follows none (a 3xx then
            raises ``HTTPError``).
        allowed_hosts: When given, the only hosts allowed (every hop).
        private_hosts: Hosts you run yourself that may resolve to private
            addresses; never fill this from request data.
        resolver: ``resolver(host, port)`` returns the addresses; defaults
            to ``socket.getaddrinfo``.
        context: TLS context for https (default: verified, system CAs).

    Returns:
        The response, fully read.

    Raises:
        rite.net.ip.UnsafeAddressError: A hop's URL or host is refused (a
            ``ValueError``).
        ValueError: A negative ``max_bytes`` or ``max_redirects``, or a
            body larger than ``max_bytes``.
        urllib.error.HTTPError: A non-2xx answer, including a 3xx past
            ``max_redirects`` or without ``Location``.
        urllib.error.URLError: The connection failed (an ``OSError``, as
            is a timeout).
        http.client.HTTPException: A protocol error, such as a body cut
            short of its ``Content-Length``.

    Example:
        >>> request_open_public("http://169.254.169.254/latest/meta-data/")
        Traceback (most recent call last):
        ...
        rite.net.ip.ip_unsafe_address_error.UnsafeAddressError: 169.254.169.254 resolves to a non-public address (169.254.169.254)
    """
    if max_bytes < 0 or max_redirects < 0:
        raise ValueError("max_bytes and max_redirects must not be negative")
    current_url = url
    current_method = method.upper()
    payload = data.encode("utf-8") if isinstance(data, str) else data
    current_headers = dict(headers or {})
    for hop in range(max_redirects + 1):
        addresses = url_check_outbound(
            current_url,
            allowed_hosts=allowed_hosts,
            private_hosts=private_hosts,
            resolver=resolver,
        )
        request = Request(
            current_url,
            data=payload,
            headers=current_headers,
            method=current_method,
        )
        opener = pinned_opener(addresses, context)
        try:
            response = opener.open(request, timeout=timeout)
        except HTTPError as error:
            location = error.headers.get("Location") if error.headers else None
            if (
                error.code not in _REDIRECTS
                or not location
                or hop >= max_redirects
            ):
                raise
            error.close()
            next_url = urljoin(current_url, location.strip())
            # Checked here too, so the origin comparison never sees junk.
            url_check_outbound(
                next_url,
                allowed_hosts=allowed_hosts,
                private_hosts=private_hosts,
                resolver=resolver,
            )
            if _origin(next_url) != _origin(current_url):
                current_headers = {
                    key: value
                    for key, value in current_headers.items()
                    if key.lower() not in _CREDENTIAL_HEADERS
                }
            if (
                error.code == 303
                and current_method != "HEAD"
                or (
                    error.code in (301, 302)
                    and current_method not in ("GET", "HEAD")
                )
            ):
                current_method = "GET"
                payload = None
                current_headers = {
                    key: value
                    for key, value in current_headers.items()
                    if key.lower() not in _BODY_HEADERS
                }
            current_url = next_url
            continue
        with response:
            body = read_capped(response, max_bytes)
            return RequestResponse(
                status=response.status,
                headers=response.headers,
                body=body,
                url=current_url,
            )
    raise AssertionError("unreachable")  # pragma: no cover


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["request_open_public"]
