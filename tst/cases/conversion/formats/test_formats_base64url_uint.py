# =============================================================================
# Test: formats_base64url_uint
# =============================================================================

"""
Tests for rite.conversion.formats.formats_base64url_uint.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.formats.formats_base64url_uint import (
    formats_base64url_uint,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [(65537, "AQAB"), (0, "AA"), (255, "_w"), (2**64, "AQAAAAAAAAAA")],
)
def test_formats_base64url_uint(value: int, expected: str) -> None:
    """Minimal big-endian bytes, base64url without padding."""
    assert formats_base64url_uint(value) == expected


def test_formats_base64url_uint_refuses_negative() -> None:
    """A negative int raises ValueError (not OverflowError)."""
    with pytest.raises(ValueError):
        formats_base64url_uint(-1)
