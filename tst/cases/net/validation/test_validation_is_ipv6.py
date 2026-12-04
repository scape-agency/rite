# =============================================================================
# Test: validation_is_ipv6
# =============================================================================

"""
Tests for rite.net.validation.validation_is_ipv6.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.validation.validation_is_ipv6 import validation_is_ipv6

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "ip,expected",
    [
        ("::1", True),
        ("::", True),
        ("2001:db8::1", True),
        ("2001:DB8:0:0:0:0:0:1", True),
        ("::ffff:192.0.2.1", True),
        ("[::1]", False),
        ("[::1]:443", False),
        ("fe80::1%eth0", False),
        ("2001:db8::g", False),
        ("1::2::3", False),
        ("192.0.2.1", False),
        (" ::1", False),
        ("", False),
        (None, False),
        (1, False),
        (b"::1", False),
    ],
)
def test_validation_is_ipv6(ip: Any, expected: bool) -> None:
    """Only bare IPv6 text is accepted."""
    assert validation_is_ipv6(ip) is expected


def test_validation_is_ipv6_zone() -> None:
    """allow_zone accepts a zone suffix."""
    assert validation_is_ipv6("fe80::1%eth0", allow_zone=True) is True
    assert validation_is_ipv6("fe80::1%", allow_zone=True) is False
