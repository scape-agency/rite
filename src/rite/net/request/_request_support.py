# =============================================================================
# Docstring
# =============================================================================

"""
Request Support
===============

Private helpers shared by the request functions: a urllib opener limited
to http(s), a size-capped body reader and charset-aware decoding.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import codecs
from email.message import Message
import http.client
from typing import Any
from urllib.error import URLError
from urllib.parse import urlsplit
import urllib.request

# =============================================================================
# Constants
# =============================================================================

#: Default largest response body read (10 MiB).
DEFAULT_MAX_BYTES: int = 10 * 1024 * 1024

#: Bytes read per chunk.
_CHUNK_BYTES: int = 64 * 1024

#: The schemes a request may use.
_SCHEMES: tuple[str, ...] = ("http", "https")

# =============================================================================
# Functions
# =============================================================================


def check_scheme(url: Any) -> str:
    """
    Return ``url`` when it is an http(s) URL with a host.

    Args:
        url: The URL.

    Returns:
        The URL, unchanged.

    Raises:
        ValueError: Not text, another scheme (``file``, ``ftp``, ``data``)
            or no host.
    """
    if not isinstance(url, str):
        raise ValueError("the URL is not text")
    try:
        parts = urlsplit(url)
    except ValueError as error:
        raise ValueError(f"malformed URL: {url!r}") from error
    if parts.scheme.lower() not in _SCHEMES:
        raise ValueError(
            f"only http and https URLs are requested, not {parts.scheme!r}"
        )
    if not parts.netloc:
        raise ValueError(f"the URL has no host: {url!r}")
    return url


def plain_opener(use_proxies: bool) -> urllib.request.OpenerDirector:
    """
    Build an opener with only the http(s) handlers (no file/ftp/data).

    Redirects are followed by urllib; a redirect to another scheme fails.

    Args:
        use_proxies: Honour the ``*_proxy`` environment variables.

    Returns:
        The opener.
    """
    opener = urllib.request.OpenerDirector()
    handlers: list[urllib.request.BaseHandler] = [
        urllib.request.UnknownHandler(),
        urllib.request.HTTPDefaultErrorHandler(),
        urllib.request.HTTPRedirectHandler(),
        urllib.request.HTTPErrorProcessor(),
        urllib.request.HTTPHandler(),
        urllib.request.HTTPSHandler(),
    ]
    if use_proxies:
        handlers.insert(0, urllib.request.ProxyHandler())
    for handler in handlers:
        opener.add_handler(handler)
    return opener


def read_capped(response: Any, max_bytes: int) -> bytes:
    """
    Read a response body, refusing one larger than ``max_bytes``.

    Args:
        response: The ``http.client.HTTPResponse``.
        max_bytes: The largest body accepted.

    Returns:
        The body.

    Raises:
        ValueError: The body (or its ``Content-Length``) is too large.
        http.client.IncompleteRead: The body ended before its
            ``Content-Length``.
    """
    declared = response.headers.get("Content-Length")
    if declared is not None and declared.strip().isdigit():
        if int(declared.strip()) > max_bytes:
            raise ValueError(f"the response is larger than {max_bytes} bytes")
    chunks: list[bytes] = []
    size = 0
    while size <= max_bytes:
        chunk = response.read(min(_CHUNK_BYTES, max_bytes + 1 - size))
        if not chunk:
            break
        chunks.append(chunk)
        size += len(chunk)
    if size > max_bytes:
        raise ValueError(f"the response is larger than {max_bytes} bytes")
    missing = getattr(response, "length", None)
    if isinstance(missing, int) and missing > 0:
        raise http.client.IncompleteRead(b"".join(chunks), missing)
    return b"".join(chunks)


def decode_body(body: bytes, headers: Message | None) -> str:
    """
    Decode ``body`` with the ``Content-Type`` charset (UTF-8 otherwise).

    Args:
        body: The raw body.
        headers: The response headers.

    Returns:
        The text; undecodable bytes become U+FFFD.
    """
    charset = (
        headers.get_content_charset() if headers is not None else None
    ) or ("utf-8")
    try:
        codecs.lookup(charset)
    except LookupError:
        charset = "utf-8"
    return body.decode(charset, errors="replace")


def send(
    request: urllib.request.Request,
    *,
    timeout: float,
    max_bytes: int,
    use_proxies: bool,
) -> str:
    """
    Send ``request`` and return its decoded, size-capped body.

    Args:
        request: The prepared request.
        timeout: Socket timeout in seconds.
        max_bytes: The largest body accepted.
        use_proxies: Honour the environment proxies.

    Returns:
        The body text.

    Raises:
        urllib.error.HTTPError: A non-2xx answer (``.code`` is the status).
        urllib.error.URLError: The request failed.
        ValueError: The body is too large.
    """
    opener = plain_opener(use_proxies)
    try:
        with opener.open(request, timeout=timeout) as response:
            body = read_capped(response, max_bytes)
            return decode_body(body, response.headers)
    except http.client.HTTPException as error:
        raise URLError(
            f"{request.get_method()} request failed: {error!r}"
        ) from error


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "DEFAULT_MAX_BYTES",
    "check_scheme",
    "decode_body",
    "plain_opener",
    "read_capped",
    "send",
]
