# =============================================================================
# Test: ip_is_public
# =============================================================================

"""
Tests for rite.net.ip.ip_is_public.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import ipaddress

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.ip.ip_is_public import (
    ip_is_public,
    IPV4_EMBEDDING_NETWORKS,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "address",
    ["93.184.216.34", "8.8.8.8", "2606:4700::1111", " 1.1.1.1 "],
)
def test_ip_is_public_true(address: str) -> None:
    """Global unicast addresses are public."""
    assert ip_is_public(address) is True


@pytest.mark.security
@pytest.mark.parametrize(
    "address",
    [
        "127.0.0.1",
        "10.0.0.1",
        "172.16.0.1",
        "192.168.1.1",
        "169.254.169.254",
        "100.64.0.1",
        "0.0.0.0",
        "255.255.255.255",
        "224.0.0.1",
        "240.0.0.1",
        "192.0.2.1",
        "::1",
        "::",
        "fe80::1",
        "fe80::1%eth0",
        "fc00::1",
        "fec0::1",
        "ff02::1",
        "::ffff:127.0.0.1",
        "::ffff:8.8.8.8",
        "::127.0.0.1",
        "64:ff9b::a9fe:a9fe",
        "64:ff9b:1::1",
        "2002:7f00:1::",
        "2001::1",
        "2001:db8::1",
        "4000::1",
    ],
)
def test_ip_is_public_false(address: str) -> None:
    """Private, special and IPv4-embedding addresses are refused."""
    assert ip_is_public(address) is False


def test_ip_is_public_objects() -> None:
    """ipaddress objects are accepted."""
    assert ip_is_public(ipaddress.ip_address("8.8.8.8")) is True
    assert ip_is_public(ipaddress.ip_address("::ffff:8.8.8.8")) is False
    assert len(IPV4_EMBEDDING_NETWORKS) == 7


@pytest.mark.parametrize("address", ["nope", "", "1.2.3.4:80", None, 1])
def test_ip_is_public_invalid(address: object) -> None:
    """Non-addresses raise ValueError."""
    with pytest.raises(ValueError):
        ip_is_public(address)  # type: ignore[arg-type]
