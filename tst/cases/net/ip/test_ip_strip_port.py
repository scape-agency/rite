# =============================================================================
# Test: ip_strip_port
# =============================================================================

"""
Tests for rite.net.ip.ip_strip_port.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.ip.ip_strip_port import ip_strip_port

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value,expected",
    [
        ("89.19.63.96:49342", "89.19.63.96"),
        ("89.19.63.96", "89.19.63.96"),
        ("[::1]:443", "::1"),
        ("[::1]", "::1"),
        ("[ ::1 ]:443", "::1"),
        ("[::1", "::1"),
        ("2001:db8::1", "2001:db8::1"),
        ("  10.0.0.1:80  ", "10.0.0.1"),
        ("host:8080", "host"),
        ("", ""),
        ("   ", ""),
        (None, ""),
    ],
)
def test_ip_strip_port(value: str | None, expected: str) -> None:
    """A port and brackets are removed; IPv6 keeps its colons."""
    assert ip_strip_port(value) == expected
