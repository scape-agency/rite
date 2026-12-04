# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Forwarded Client
=====================

Resolve the client address from the peer address and ``X-Forwarded-For``
behind a known number of trusted reverse proxies.

Examples
--------
>>> from rite.net.http import http_forwarded_client
>>> http_forwarded_client("127.0.0.1", "198.51.100.7")
'198.51.100.7'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import ipaddress
from typing import Any

# Import | Local Modules
from ..ip.ip_parse import ip_parse

# =============================================================================
# Constants
# =============================================================================

_LOOPBACK_NETWORKS: tuple[
    ipaddress.IPv4Network | ipaddress.IPv6Network, ...
] = (
    ipaddress.ip_network("127.0.0.0/8"),
    ipaddress.ip_network("::1/128"),
)

# =============================================================================
# Functions
# =============================================================================


def http_forwarded_client(
    remote_addr: Any,
    forwarded_for: Any,
    proxy_count: int | None = None,
) -> str | None:
    """
    Return the client address, honouring ``X-Forwarded-For`` only from
    trusted proxies.

    ``X-Forwarded-For`` is read from the right: with ``N`` trusted proxies
    the client is the ``N``-th hop from the right (each proxy appends the
    address it received the request from), so entries further left, which
    the client controls, are ignored. A malformed hop, or fewer hops than
    proxies, falls back to the peer. Addresses are normalised (port and
    brackets dropped, IPv4-mapped IPv6 as IPv4, see :func:`ip_parse`).

    Args:
        remote_addr: The socket peer (``REMOTE_ADDR``); empty for a unix
            socket.
        forwarded_for: The ``X-Forwarded-For`` header value, or ``None``.
        proxy_count: Number of reverse proxies in front of the app.
            ``None`` (the default) trusts one proxy, and only when the peer
            is loopback or a unix socket; ``0`` (or negative) ignores the
            header; ``N > 0`` asserts the topology and trusts any peer.

    Returns:
        The client address, or ``None`` when it cannot be determined (an
        unparsable peer, or a unix socket without a usable header).

    Example:
        >>> http_forwarded_client("10.0.0.2", "1.1.1.1, 203.0.113.9", 1)
        '203.0.113.9'
        >>> http_forwarded_client("203.0.113.5", "1.1.1.1")
        '203.0.113.5'
        >>> http_forwarded_client("10.0.0.2", "1.1.1.1", 0)
        '10.0.0.2'
    """
    raw_peer = str(remote_addr or "").strip()
    peer = ip_parse(raw_peer)
    if raw_peer and peer is None:
        return None
    peer_text = str(peer) if peer is not None else None
    if proxy_count is not None:
        if isinstance(proxy_count, bool) or not isinstance(proxy_count, int):
            raise TypeError("proxy_count must be an int or None")
        trusted = proxy_count > 0
        count = proxy_count
    else:
        trusted = peer is None or any(
            peer.version == net.version and peer in net
            for net in _LOOPBACK_NETWORKS
        )
        count = 1
    if not trusted:
        return peer_text
    hops = [
        hop.strip()
        for hop in str(forwarded_for or "").split(",")
        if hop.strip()
    ]
    if not hops:
        return peer_text
    if len(hops) < count:
        if peer_text is not None:
            return peer_text
        count = len(hops)
    address = ip_parse(hops[-count])
    return str(address) if address is not None else peer_text


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_forwarded_client"]
