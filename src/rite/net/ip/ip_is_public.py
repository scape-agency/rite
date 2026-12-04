# =============================================================================
# Docstring
# =============================================================================

"""
IP Is Public
============

Decide whether an IP address is a public (global unicast) address: the
SSRF rule for outbound requests.

Examples
--------
>>> from rite.net.ip import ip_is_public
>>> ip_is_public("93.184.216.34")
True
>>> ip_is_public("169.254.169.254")
False

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import ipaddress

# =============================================================================
# Constants
# =============================================================================

#: IPv6 ranges that embed or translate to an IPv4 address (or tunnel to one).
IPV4_EMBEDDING_NETWORKS: tuple[ipaddress.IPv6Network, ...] = tuple(
    ipaddress.IPv6Network(network)
    for network in (
        "::/96",  # IPv4-compatible (deprecated), also ::1 and ::
        "::ffff:0:0/96",  # IPv4-mapped
        "::ffff:0:0:0/96",  # SIIT IPv4-translated (::ffff:0:a.b.c.d)
        "64:ff9b::/96",  # NAT64 well-known prefix
        "64:ff9b:1::/48",  # NAT64 local-use prefix
        "2002::/16",  # 6to4
        "2001::/32",  # Teredo
    )
)

#: The shared address space of carrier-grade NAT (RFC 6598).
SHARED_ADDRESS_SPACE: ipaddress.IPv4Network = ipaddress.IPv4Network(
    "100.64.0.0/10"
)

#: The only IPv6 range that holds global unicast addresses (RFC 4291).
IPV6_GLOBAL_UNICAST: ipaddress.IPv6Network = ipaddress.IPv6Network("2000::/3")

# =============================================================================
# Functions
# =============================================================================


def ip_is_public(
    address: str | ipaddress.IPv4Address | ipaddress.IPv6Address,
) -> bool:
    """
    Return whether ``address`` is a public (global unicast) IP address.

    Refused: private, loopback, link-local, multicast, reserved,
    unspecified and shared (CGNAT) addresses, every IPv6 range that embeds
    or tunnels to IPv4 (mapped, NAT64, 6to4, Teredo: the IPv4 inside could
    be private), site-local IPv6 and anything outside ``2000::/3``.

    Args:
        address: An IP address, as text or an ``ipaddress`` object; an IPv6
            zone suffix (``fe80::1%eth0``) is ignored. No port or brackets.

    Returns:
        ``True`` for a public address, ``False`` otherwise.

    Raises:
        ValueError: ``address`` is not an IP address.

    Example:
        >>> ip_is_public("2606:4700::1111")
        True
        >>> ip_is_public("64:ff9b::a9fe:a9fe")
        False
        >>> ip_is_public("100.64.0.1")
        False
    """
    ip: ipaddress.IPv4Address | ipaddress.IPv6Address
    if isinstance(address, (ipaddress.IPv4Address, ipaddress.IPv6Address)):
        ip = address
    elif isinstance(address, str):
        ip = ipaddress.ip_address(address.strip().split("%", 1)[0])
    else:
        raise ValueError(f"not an IP address: {address!r}")
    if isinstance(ip, ipaddress.IPv6Address):
        if ip.ipv4_mapped is not None or any(
            ip in network for network in IPV4_EMBEDDING_NETWORKS
        ):
            return False
        if ip.is_site_local or ip not in IPV6_GLOBAL_UNICAST:
            return False
    elif ip in SHARED_ADDRESS_SPACE:
        return False
    return (
        ip.is_global
        and not ip.is_private
        and not ip.is_loopback
        and not ip.is_link_local
        and not ip.is_multicast
        and not ip.is_reserved
        and not ip.is_unspecified
    )


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "IPV4_EMBEDDING_NETWORKS",
    "IPV6_GLOBAL_UNICAST",
    "SHARED_ADDRESS_SPACE",
    "ip_is_public",
]
