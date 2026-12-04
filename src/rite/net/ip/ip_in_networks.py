# =============================================================================
# Docstring
# =============================================================================

"""
IP In Networks
==============

Check an IP address against a list of addresses and CIDR ranges.

Examples
--------
>>> from rite.net.ip import ip_in_networks
>>> ip_in_networks("10.1.2.3", ["10.0.0.0/8", "192.0.2.1"])
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
from functools import lru_cache
import ipaddress
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: IPv4-mapped IPv6 addresses (RFC 4291 section 2.5.5.2).
_MAPPED_NETWORK: ipaddress.IPv6Network = ipaddress.IPv6Network("::ffff:0:0/96")

#: Prefix length of the mapped range.
_MAPPED_PREFIX: int = 96

# =============================================================================
# Functions
# =============================================================================


@lru_cache(maxsize=128)
def _parse_entries(
    entries: tuple[str, ...],
) -> tuple[
    tuple[ipaddress.IPv4Network | ipaddress.IPv6Network, ...],
    frozenset[ipaddress.IPv4Address | ipaddress.IPv6Address],
]:
    """
    Parse ``entries`` into CIDR networks and exact addresses.

    Each entry is parsed on its own, so one malformed entry is skipped
    instead of aborting the check; surrounding whitespace is ignored (a
    padded entry from a comma-separated setting must not fail open). An
    IPv4-mapped entry is also recorded in its IPv4 form.

    Args:
        entries: Addresses and CIDR ranges, as text.

    Returns:
        The networks and the exact addresses.
    """
    networks: list[ipaddress.IPv4Network | ipaddress.IPv6Network] = []
    addresses: set[ipaddress.IPv4Address | ipaddress.IPv6Address] = set()
    for raw in entries:
        entry = raw.strip()
        try:
            if "/" in entry:
                network = ipaddress.ip_network(entry, strict=False)
                networks.append(network)
                if (
                    isinstance(network, ipaddress.IPv6Network)
                    and network.prefixlen >= _MAPPED_PREFIX
                    and network.subnet_of(_MAPPED_NETWORK)
                ):
                    mapped_base = network.network_address.ipv4_mapped
                    networks.append(
                        ipaddress.ip_network(
                            (
                                str(mapped_base),
                                network.prefixlen - _MAPPED_PREFIX,
                            ),
                        ),
                    )
            elif entry:
                address = ipaddress.ip_address(entry)
                addresses.add(address)
                mapped = getattr(address, "ipv4_mapped", None)
                if mapped is not None:
                    addresses.add(mapped)
        except ValueError:
            continue
    return tuple(networks), frozenset(addresses)


def ip_in_networks(ip: Any, entries: Iterable[Any]) -> bool:
    """
    Return ``True`` when ``ip`` matches one of ``entries``.

    Addresses are compared parsed, so IPv6 case and zero-compression do
    not matter, and an IPv4-mapped IPv6 address (``::ffff:1.2.3.4``) also
    matches the equivalent IPv4 entries. An unparsable ``ip`` never
    matches; malformed entries are skipped. Parsed entry lists are cached.

    Args:
        ip: Candidate address (text or an ``ipaddress`` object; no port).
        entries: Exact addresses and/or CIDR ranges (``10.0.0.0/8``; host
            bits are allowed), as text. A lone string is one entry.

    Returns:
        ``True`` if ``ip`` is covered by ``entries``, else ``False``.

    Example:
        >>> ip_in_networks("::ffff:10.0.0.1", ["10.0.0.0/8"])
        True
        >>> ip_in_networks("8.8.8.8", ["10.0.0.0/8", "junk"])
        False
        >>> ip_in_networks("nope", ["0.0.0.0/0"])
        False
    """
    if ip is None or isinstance(ip, bool) or isinstance(ip, int):
        return False
    try:
        addr = ipaddress.ip_address(str(ip).strip())
    except ValueError:
        return False
    candidates: list[ipaddress.IPv4Address | ipaddress.IPv6Address] = [addr]
    mapped = getattr(addr, "ipv4_mapped", None)
    if mapped is not None:
        candidates.append(mapped)
    if isinstance(entries, str):
        entries = (entries,)
    networks, addresses = _parse_entries(
        tuple(str(entry) for entry in entries if entry is not None)
    )
    if any(c in addresses for c in candidates):
        return True
    return any(
        c.version == network.version and c in network
        for network in networks
        for c in candidates
    )


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["ip_in_networks"]
