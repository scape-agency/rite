# =============================================================================
# Docstring
# =============================================================================

"""
IP Truncate
===========

Anonymise an IP address by keeping only its network prefix.

Examples
--------
>>> from rite.net.ip import ip_truncate
>>> ip_truncate("203.0.113.77")
'203.0.113.0'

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
from .ip_parse import ip_parse

# =============================================================================
# Functions
# =============================================================================


def ip_truncate(
    value: Any,
    v4_prefix: int = 24,
    v6_prefix: int = 48,
) -> str | None:
    """
    Return the network address of ``value`` at the given prefix length.

    The usual anonymisation: ``/24`` for IPv4 and ``/48`` for IPv6 zero the
    host part, so the result still tells networks apart but no longer
    names a subscriber. An IPv4-mapped IPv6 address is truncated as IPv4;
    a port and brackets are dropped first (see :func:`ip_parse`).

    Args:
        value: The address (text or an ``ipaddress`` object).
        v4_prefix: Bits kept of an IPv4 address (0-32).
        v6_prefix: Bits kept of an IPv6 address (0-128).

    Returns:
        The truncated address, or ``None`` when ``value`` is not an IP
        address.

    Raises:
        ValueError: A prefix length is out of range.

    Example:
        >>> ip_truncate("2001:db8:abcd:12::1")
        '2001:db8:abcd::'
        >>> ip_truncate("203.0.113.77", v4_prefix=16)
        '203.0.0.0'
        >>> ip_truncate("junk") is None
        True
    """
    for prefix, top in ((v4_prefix, 32), (v6_prefix, 128)):
        if isinstance(prefix, bool) or not 0 <= prefix <= top:
            raise ValueError(f"prefix length out of range: {prefix!r}")
    address = ip_parse(value)
    if address is None:
        return None
    prefix = v4_prefix if address.version == 4 else v6_prefix
    network = ipaddress.ip_network(f"{address}/{prefix}", strict=False)
    return str(network.network_address)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["ip_truncate"]
