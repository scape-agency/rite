# =============================================================================
# Test: ip_truncate
# =============================================================================

"""
Tests for rite.net.ip.ip_truncate.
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
from rite.net.ip.ip_truncate import ip_truncate

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value,kwargs,expected",
    [
        ("203.0.113.77", {}, "203.0.113.0"),
        ("203.0.113.77:443", {}, "203.0.113.0"),
        ("203.0.113.77", {"v4_prefix": 16}, "203.0.0.0"),
        ("203.0.113.77", {"v4_prefix": 32}, "203.0.113.77"),
        ("203.0.113.77", {"v4_prefix": 0}, "0.0.0.0"),
        ("2001:db8:abcd:12::1", {}, "2001:db8:abcd::"),
        ("2001:db8:abcd:12ff::1", {"v6_prefix": 56}, "2001:db8:abcd:1200::"),
        ("::ffff:203.0.113.77", {}, "203.0.113.0"),
        ("junk", {}, None),
        (None, {}, None),
        ("", {}, None),
    ],
)
def test_ip_truncate(
    value: Any, kwargs: dict[str, int], expected: Any
) -> None:
    """The host part is zeroed at the prefix length."""
    assert ip_truncate(value, **kwargs) == expected


@pytest.mark.parametrize(
    "kwargs",
    [
        {"v4_prefix": 33},
        {"v4_prefix": -1},
        {"v6_prefix": 129},
        {"v4_prefix": True},
    ],
)
def test_ip_truncate_bad_prefix(kwargs: dict[str, Any]) -> None:
    """An out-of-range prefix raises ValueError."""
    with pytest.raises(ValueError):
        ip_truncate("10.0.0.1", **kwargs)
