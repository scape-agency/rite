# =============================================================================
# Docstring
# =============================================================================

"""
Request Response
================

The answer :func:`rite.net.request.request_open_public` returns.

Examples
--------
>>> from email.message import Message
>>> from rite.net.request import RequestResponse
>>> RequestResponse(200, Message(), b"ok", "https://example.org/").text
'ok'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from email.message import Message
from typing import NamedTuple

# Import | Local Modules
from ._request_support import decode_body

# =============================================================================
# Classes
# =============================================================================


class RequestResponse(NamedTuple):
    """
    A fully read HTTP response.

    Attributes:
        status: The HTTP status code (2xx).
        headers: The response headers (case-insensitive ``get``).
        body: The raw body.
        url: The final URL, after redirects.

    Example:
        >>> response = RequestResponse(200, Message(), b"{}", "https://x.org/")
        >>> response.status
        200
    """

    status: int
    headers: Message
    body: bytes
    url: str

    @property
    def text(self) -> str:
        """
        The body decoded with the ``Content-Type`` charset (UTF-8 if none).

        Returns:
            The text; undecodable bytes become U+FFFD.
        """
        return decode_body(self.body, self.headers)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["RequestResponse"]
