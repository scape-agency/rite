# =============================================================================
# Docstring
# =============================================================================

"""
POST Request
============

Make HTTP POST request.

Examples
--------
>>> from rite.net.request import request_post
>>> response = request_post(
...     "https://api.example.com/data",
...     data={"key": "value"}
... )  # doctest: +SKIP

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Mapping
from typing import Any
from urllib.parse import urlencode
from urllib.request import Request

# Import | Local Modules
from ._request_support import check_scheme, DEFAULT_MAX_BYTES, send

# =============================================================================
# Functions
# =============================================================================


def request_post(
    url: str,
    data: Mapping[str, Any] | bytes | str | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 30.0,
    *,
    max_bytes: int = DEFAULT_MAX_BYTES,
    use_proxies: bool = False,
) -> str:
    """
    Make an HTTP POST request and return the body as text.

    Only ``http`` and ``https`` URLs are requested. This is not an SSRF
    guard: for URLs from outside use :func:`request_open_public`.

    Args:
        url: URL to request.
        data: The body: a mapping is form-encoded
            (``application/x-www-form-urlencoded``; a sequence value
            repeats its key), text is UTF-8 encoded, bytes are sent as
            they are, ``None`` sends an empty body.
        headers: Optional request headers.
        timeout: Socket timeout in seconds.
        max_bytes: The largest body read; a larger one raises.
        use_proxies: Honour the ``*_proxy`` environment variables.

    Returns:
        The body, decoded with the ``Content-Type`` charset (UTF-8 when
        none is given).

    Raises:
        ValueError: Not an http(s) URL, a negative ``max_bytes``, or a
            body larger than ``max_bytes``.
        urllib.error.HTTPError: A non-2xx answer; ``.code`` holds the
            status.
        urllib.error.URLError: The request failed.

    Examples:
        >>> response = request_post(
        ...     "http://httpbin.org/post",
        ...     data={"test": "data"}
        ... )  # doctest: +SKIP
    """
    check_scheme(url)
    if max_bytes < 0:
        raise ValueError("max_bytes must not be negative")
    request_headers = dict(headers or {})
    payload: bytes
    if isinstance(data, Mapping):
        payload = urlencode(data, doseq=True).encode("utf-8")
        if not any(key.lower() == "content-type" for key in request_headers):
            request_headers["Content-Type"] = (
                "application/x-www-form-urlencoded"
            )
    elif isinstance(data, str):
        payload = data.encode("utf-8")
    elif data is None:
        payload = b""
    else:
        payload = bytes(data)
    request = Request(
        url, data=payload, headers=request_headers, method="POST"
    )
    return send(
        request, timeout=timeout, max_bytes=max_bytes, use_proxies=use_proxies
    )


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["request_post"]
