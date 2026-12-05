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
from collections.abc import Sequence
import functools
import http.client
import socket
import ssl
from typing import Any
import urllib.request

# =============================================================================
# Functions | Helpers
# =============================================================================


def _as_addresses(address: str | Sequence[str]) -> tuple[str, ...]:
    """
    Return the vetted addresses as a tuple.

    Args:
        address: One IP address, or several in the order to try.

    Returns:
        The addresses.
    """
    return (address,) if isinstance(address, str) else tuple(address)


def _connect(
    addresses: tuple[str, ...],
    port: int,
    timeout: Any,
    source_address: Any,
) -> socket.socket:
    """
    Open a socket to the first of ``addresses`` that accepts.

    Like ``socket.create_connection`` for a name with several addresses,
    but over vetted addresses only: no DNS lookup happens here. Each
    address gets the full ``timeout``.

    Args:
        addresses: The vetted IP addresses, in order.
        port: The port.
        timeout: The socket timeout.
        source_address: The local address to bind, or ``None``.

    Returns:
        The connected socket.

    Raises:
        OSError: No address accepted (the last address's error), or there
            was no address.
    """
    error: OSError = OSError("no address to connect to")
    for address in addresses:
        try:
            return socket.create_connection(
                (address, port), timeout, source_address
            )
        except OSError as exc:
            error = exc
    raise error


# =============================================================================
# Classes
# =============================================================================


class PinnedHTTPConnection(http.client.HTTPConnection):
    """
    An HTTP connection to ``host`` that opens its socket to ``address``.

    ``host`` still names the ``Host`` header; no DNS lookup happens at
    connect time. With several addresses, the first that accepts is used.
    """

    def __init__(
        self, host: str, *, address: str | Sequence[str], **kwargs: Any
    ) -> None:
        """
        Initialise the connection.

        Args:
            host: Host name (and optional ``:port``) of the request.
            address: The IP address to connect to, or several to try in
                order.
            **kwargs: ``http.client.HTTPConnection`` keyword arguments.
        """
        super().__init__(host, **kwargs)
        self.pinned_addresses = _as_addresses(address)

    def connect(self) -> None:
        """Open the socket to a pinned address, without a DNS lookup."""
        self.sock = _connect(
            self.pinned_addresses,
            self.port,
            self.timeout,
            getattr(self, "source_address", None),
        )


class PinnedHTTPSConnection(http.client.HTTPSConnection):
    """
    An HTTPS connection to ``host`` that opens its socket to ``address``
    (the first that accepts, when there are several).

    TLS is negotiated for ``host`` (SNI and certificate verification use
    the name, not the address), so pinning does not weaken the checks.
    """

    def __init__(
        self, host: str, *, address: str | Sequence[str], **kwargs: Any
    ) -> None:
        """
        Initialise the connection.

        Args:
            host: Host name (and optional ``:port``) of the request.
            address: The IP address to connect to, or several to try in
                order.
            **kwargs: ``http.client.HTTPSConnection`` keyword arguments.
        """
        super().__init__(host, **kwargs)
        self.pinned_addresses = _as_addresses(address)

    def connect(self) -> None:
        """Open the socket to a pinned address and wrap it in TLS."""
        sock = _connect(
            self.pinned_addresses,
            self.port,
            self.timeout,
            getattr(self, "source_address", None),
        )
        context: ssl.SSLContext = self._context  # type: ignore[attr-defined]
        self.sock = context.wrap_socket(sock, server_hostname=self.host)


class PinnedHTTPHandler(urllib.request.HTTPHandler):
    """HTTP handler whose connections go to a vetted address."""

    def __init__(self, address: str | Sequence[str]) -> None:
        """
        Keep ``address`` as the one every connection opens a socket to.

        Args:
            address: The IP address, or several to try in order.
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
        address: str | Sequence[str],
        context: ssl.SSLContext | None = None,
    ) -> None:
        """
        Keep ``address`` (and the TLS context) for every connection.

        Args:
            address: The IP address, or several to try in order.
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
    address: str | Sequence[str],
    context: ssl.SSLContext | None = None,
) -> urllib.request.OpenerDirector:
    """
    Build an opener that connects to ``address`` and follows no redirect.

    No ``ProxyHandler`` (environment proxies would hide the real peer), no
    redirect handler (a 3xx raises ``HTTPError``; the caller re-validates
    the target) and no ``file``/``ftp``/``data`` handlers.

    Args:
        address: The vetted IP address, or several to try in order.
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
