# =============================================================================
# Docstring
# =============================================================================

"""
IP Parse
========

Parse an IP address as it appears in ``REMOTE_ADDR`` and proxy headers.

Examples
--------
>>> from rite.net.ip import ip_parse
>>> ip_parse("[2001:db8::1]:443")
IPv6Address('2001:db8::1')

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
from .ip_strip_port import ip_strip_port

# =============================================================================
# Functions
# =============================================================================


def ip_parse(
    value: Any,
    *,
    unmap: bool = True,
    keep_zone: bool = False,
) -> ipaddress.IPv4Address | ipaddress.IPv6Address | None:
    """
    Parse an address from a request header or ``REMOTE_ADDR``.

    Accepts a bare address, ``v4:port``, ``[v6]`` and ``[v6]:port`` (some
    proxies add the port), and an ``ipaddress`` object. Never raises.

    Args:
        value: The raw address (``None`` and non-text give ``None``).
        unmap: Return an IPv4-mapped IPv6 address (``::ffff:10.0.0.1``,
            as seen on dual-stack sockets) as IPv4, so it matches IPv4
            networks and one client gets one spelling.
        keep_zone: Keep an IPv6 zone (``fe80::1%eth0``). Off by default:
            a zone only means something on this host, and databases
            (``inet``) refuse it.

    Returns:
        The parsed address, or ``None`` if the value is not an IP address.

    Example:
        >>> ip_parse("203.0.113.7:8080")
        IPv4Address('203.0.113.7')
        >>> ip_parse("::ffff:10.0.0.1")
        IPv4Address('10.0.0.1')
        >>> ip_parse("fe80::1%eth0")
        IPv6Address('fe80::1')
        >>> ip_parse("not an ip") is None
        True
    """
    address: ipaddress.IPv4Address | ipaddress.IPv6Address
    if isinstance(value, (ipaddress.IPv4Address, ipaddress.IPv6Address)):
        address = value
    elif isinstance(value, str):
        raw = value.strip()
        if raw.startswith("[") and "]" not in raw:
            # An unclosed bracket is malformed, not an address.
            return None
        text = ip_strip_port(raw)
        if not text:
            return None
        try:
            address = ipaddress.ip_address(text)
        except ValueError:
            return None
    else:
        return None
    if isinstance(address, ipaddress.IPv6Address):
        if unmap and address.ipv4_mapped is not None:
            return address.ipv4_mapped
        if not keep_zone and address.scope_id:
            return ipaddress.IPv6Address(int(address))
    return address


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["ip_parse"]
