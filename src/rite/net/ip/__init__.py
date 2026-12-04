# =============================================================================
# Docstring
# =============================================================================

"""
IP Module
=========

IP address utilities: parsing request addresses, public-address (SSRF)
checks, resolution, network membership and anonymisation.

Examples
--------
>>> from rite.net.ip import ip_is_public, ip_parse
>>> ip_parse("203.0.113.7:8080")
IPv4Address('203.0.113.7')
>>> ip_is_public("10.0.0.1")
False

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .ip_in_networks import ip_in_networks
from .ip_is_public import (
    ip_is_public,
    IPV4_EMBEDDING_NETWORKS,
    IPV6_GLOBAL_UNICAST,
    SHARED_ADDRESS_SPACE,
)
from .ip_parse import ip_parse
from .ip_resolve_public import ip_resolve_public
from .ip_strip_port import ip_strip_port
from .ip_truncate import ip_truncate
from .ip_unsafe_address_error import UnsafeAddressError

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "IPV4_EMBEDDING_NETWORKS",
    "IPV6_GLOBAL_UNICAST",
    "SHARED_ADDRESS_SPACE",
    "UnsafeAddressError",
    "ip_in_networks",
    "ip_is_public",
    "ip_parse",
    "ip_resolve_public",
    "ip_strip_port",
    "ip_truncate",
]
