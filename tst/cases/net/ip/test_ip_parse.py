# =============================================================================
# Test: ip_parse
# =============================================================================

"""
Tests for rite.net.ip.ip_parse.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import ipaddress
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.ip.ip_parse import ip_parse

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value,expected",
    [
        ("203.0.113.7", "203.0.113.7"),
        ("203.0.113.7:8080", "203.0.113.7"),
        ("[2001:db8::1]:443", "2001:db8::1"),
        ("[2001:DB8::1]", "2001:db8::1"),
        ("2001:db8::1", "2001:db8::1"),
        ("::ffff:10.0.0.1", "10.0.0.1"),
        ("fe80::1%eth0", "fe80::1"),
        ("[fe80::1%eth0]:80", "fe80::1"),
        (" 10.0.0.1 ", "10.0.0.1"),
    ],
)
def test_ip_parse_valid(value: str, expected: str) -> None:
    """Addresses from headers parse, normalised."""
    assert str(ip_parse(value)) == expected


@pytest.mark.parametrize(
    "value",
    [
        None,
        "",
        "   ",
        "not an ip",
        "[::1",
        "[]",
        "256.1.1.1",
        "01.1.1.1",
        "10.0.0.1:80:90x",
        "example.com:80",
        167772161,
        b"10.0.0.1",
        True,
        "1.2.3.4\x00",
    ],
)
def test_ip_parse_invalid(value: Any) -> None:
    """Anything that is not an address gives None, never raises."""
    assert ip_parse(value) is None


def test_ip_parse_objects_and_flags() -> None:
    """ipaddress objects pass; unmap and keep_zone switch normalisation."""
    v4 = ipaddress.ip_address("192.0.2.1")
    assert ip_parse(v4) is v4
    mapped = ipaddress.ip_address("::ffff:192.0.2.1")
    assert ip_parse(mapped) == v4
    assert ip_parse("::ffff:192.0.2.1", unmap=False) == mapped
    zoned = ip_parse("fe80::1%eth0", keep_zone=True)
    assert isinstance(zoned, ipaddress.IPv6Address)
    assert zoned.scope_id == "eth0"
    assert ip_parse(ipaddress.ip_address("fe80::1%eth0")) == (
        ipaddress.ip_address("fe80::1")
    )
