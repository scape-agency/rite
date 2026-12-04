# =============================================================================
# Docstring
# =============================================================================

"""
GET Request
===========

Make HTTP GET request.

Examples
--------
>>> from rite.net.request import request_get
>>> response = request_get("https://api.example.com/data")  # doctest: +SKIP

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from urllib.request import Request

# Import | Local Modules
from ._request_support import check_scheme, DEFAULT_MAX_BYTES, send

# =============================================================================
# Functions
# =============================================================================


def request_get(
    url: str,
    headers: dict[str, str] | None = None,
    timeout: float = 30.0,
    *,
    max_bytes: int = DEFAULT_MAX_BYTES,
    use_proxies: bool = False,
) -> str:
    """
    Make an HTTP GET request and return the body as text.

    Only ``http`` and ``https`` URLs are requested (also on redirect), so
    a caller-supplied URL cannot read ``file://`` paths. This is not an
    SSRF guard: for URLs from outside use :func:`request_open_public`.

    Args:
        url: URL to request.
        headers: Optional request headers.
        timeout: Socket timeout in seconds.
        max_bytes: The largest body read; a larger one raises.
        use_proxies: Honour the ``*_proxy`` environment variables (off by
            default, so the request goes where the URL says).

    Returns:
        The body, decoded with the ``Content-Type`` charset (UTF-8 when
        none is given; undecodable bytes become U+FFFD).

    Raises:
        ValueError: Not an http(s) URL, a negative ``max_bytes``, or a
            body larger than ``max_bytes``.
        urllib.error.HTTPError: A non-2xx answer; ``.code`` holds the
            status (a subclass of ``URLError``).
        urllib.error.URLError: The request failed.

    Examples:
        >>> data = request_get("http://example.com")  # doctest: +SKIP
        >>> isinstance(data, str)  # doctest: +SKIP
        True
    """
    check_scheme(url)
    if max_bytes < 0:
        raise ValueError("max_bytes must not be negative")
    request = Request(url, headers=dict(headers or {}), method="GET")
    return send(
        request, timeout=timeout, max_bytes=max_bytes, use_proxies=use_proxies
    )


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["request_get"]
