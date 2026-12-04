# =============================================================================
# Test: ip_in_networks
# =============================================================================

"""
Tests for rite.net.ip.ip_in_networks.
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
from rite.net.ip.ip_in_networks import ip_in_networks

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "ip,entries,expected",
    [
        ("10.1.2.3", ["10.0.0.0/8"], True),
        ("10.1.2.3", ["10.1.2.3"], True),
        ("10.1.2.3", [" 10.1.2.3 "], True),
        ("10.1.2.3", ["192.168.0.0/16", "junk", "10.1.2.3/32"], True),
        ("10.1.2.3", ["10.1.2.0/24 "], True),
        ("10.1.2.3", ["10.1.2.1/24"], True),
        ("8.8.8.8", ["10.0.0.0/8"], False),
        ("::ffff:10.0.0.1", ["10.0.0.0/8"], True),
        ("::ffff:10.0.0.1", ["10.0.0.1"], True),
        ("10.0.0.1", ["::ffff:10.0.0.1"], True),
        ("10.0.0.7", ["::ffff:10.0.0.0/104"], True),
        ("2001:DB8::1", ["2001:db8::/32"], True),
        ("2001:db8::1", ["2001:0db8:0000::1"], True),
        ("1.2.3.4", ["::/0"], False),
        ("::5", ["0.0.0.0/0"], False),
        ("10.0.0.1", "10.0.0.0/8", True),
        ("10.0.0.1", [], False),
        ("10.0.0.1", [None, ""], False),
        ("nope", ["0.0.0.0/0"], False),
        ("", ["0.0.0.0/0"], False),
        (None, ["0.0.0.0/0"], False),
        (167772161, ["10.0.0.0/8"], False),
        (True, ["0.0.0.1"], False),
    ],
)
def test_ip_in_networks(ip: Any, entries: Any, expected: bool) -> None:
    """Addresses match exact entries and ranges, parsed."""
    assert ip_in_networks(ip, entries) is expected


def test_ip_in_networks_object_and_generator() -> None:
    """ipaddress objects and one-shot iterables work."""
    assert ip_in_networks(
        ipaddress.ip_address("10.0.0.1"), iter(["10.0.0.0/8"])
    )
