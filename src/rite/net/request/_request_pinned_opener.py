# =============================================================================
# Docstring
# =============================================================================

"""
Request Pinned Opener
=====================

Private: a urllib opener whose connections open their socket to one vetted
IP address instead of resolving the host name again (DNS rebinding), with
no proxy, no redirect and no non-http handlers.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import functools
import http.client
import socket
import ssl
from typing import Any
import urllib.request

# =============================================================================
# Classes
# =============================================================================


class PinnedHTTPConnection(http.client.HTTPConnection):
    """
    An HTTP connection to ``host`` that opens its socket to ``address``.

    ``host`` still names the ``Host`` header; no DNS lookup happens at
    connect time.
    """

    def __init__(self, host: str, *, address: str, **kwargs: Any) -> None:
        """
        Initialise the connection.

        Args:
            host: Host name (and optional ``:port``) of the request.
            address: The IP address to connect to.
            **kwargs: ``http.client.HTTPConnection`` keyword arguments.
        """
        super().__init__(host, **kwargs)
        self.pinned_address = address

    def connect(self) -> None:
        """Open the socket to the pinned address, without a DNS lookup."""
        self.sock = socket.create_connection(
            (self.pinned_address, self.port),
            self.timeout,
            getattr(self, "source_address", None),
        )


class PinnedHTTPSConnection(http.client.HTTPSConnection):
    """
    An HTTPS connection to ``host`` that opens its socket to ``address``.

    TLS is negotiated for ``host`` (SNI and certificate verification use
    the name, not the address), so pinning does not weaken the checks.
    """

    def __init__(self, host: str, *, address: str, **kwargs: Any) -> None:
        """
        Initialise the connection.

        Args:
            host: Host name (and optional ``:port``) of the request.
            address: The IP address to connect to.
            **kwargs: ``http.client.HTTPSConnection`` keyword arguments.
        """
        super().__init__(host, **kwargs)
        self.pinned_address = address

    def connect(self) -> None:
        """Open the socket to the pinned address and wrap it in TLS."""
        sock = socket.create_connection(
            (self.pinned_address, self.port),
            self.timeout,
            getattr(self, "source_address", None),
        )
        context: ssl.SSLContext = self._context  # type: ignore[attr-defined]
        self.sock = context.wrap_socket(sock, server_hostname=self.host)


class PinnedHTTPHandler(urllib.request.HTTPHandler):
    """HTTP handler whose connections go to a vetted address."""

    def __init__(self, address: str) -> None:
        """
        Keep ``address`` as the one every connection opens a socket to.

        Args:
            address: The IP address.
        """
        super().__init__()
        self._address = address

    def http_open(self, req: urllib.request.Request) -> Any:
        """
        Open ``req`` over a :class:`PinnedHTTPConnection`.

        Args:
            req: The request.

        Returns:
            The response.
        """
        return self.do_open(
            functools.partial(PinnedHTTPConnection, address=self._address),
            req,
        )


class PinnedHTTPSHandler(urllib.request.HTTPSHandler):
    """HTTPS handler whose connections go to a vetted address."""

    def __init__(
        self,
        address: str,
        context: ssl.SSLContext | None = None,
    ) -> None:
        """
        Keep ``address`` (and the TLS context) for every connection.

        Args:
            address: The IP address.
            context: The TLS context (default: verified, system CAs).
        """
        super().__init__(
            context=(
                context
                if context is not None
                else ssl.create_default_context()
            )
        )
        self._address = address

    def https_open(self, req: urllib.request.Request) -> Any:
        """
        Open ``req`` over a :class:`PinnedHTTPSConnection`.

        Args:
            req: The request.

        Returns:
            The response.
        """
        return self.do_open(
            functools.partial(PinnedHTTPSConnection, address=self._address),
            req,
            context=self._context,  # type: ignore[attr-defined]
        )


# =============================================================================
# Functions
# =============================================================================


def pinned_opener(
    address: str,
    context: ssl.SSLContext | None = None,
) -> urllib.request.OpenerDirector:
    """
    Build an opener that connects to ``address`` and follows no redirect.

    No ``ProxyHandler`` (environment proxies would hide the real peer), no
    redirect handler (a 3xx raises ``HTTPError``; the caller re-validates
    the target) and no ``file``/``ftp``/``data`` handlers.

    Args:
        address: The vetted IP address.
        context: The TLS context for https.

    Returns:
        The opener.
    """
    opener = urllib.request.OpenerDirector()
    for handler in (
        urllib.request.UnknownHandler(),
        urllib.request.HTTPDefaultErrorHandler(),
        urllib.request.HTTPErrorProcessor(),
        PinnedHTTPHandler(address),
        PinnedHTTPSHandler(address, context),
    ):
        opener.add_handler(handler)
    return opener


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "PinnedHTTPConnection",
    "PinnedHTTPHandler",
    "PinnedHTTPSConnection",
    "PinnedHTTPSHandler",
    "pinned_opener",
]
