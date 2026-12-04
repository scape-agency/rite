# =============================================================================
# Test: UnsafeAddressError
# =============================================================================

"""
Tests for rite.net.ip.ip_unsafe_address_error.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.ip import UnsafeAddressError

# =============================================================================
# Test Functions
# =============================================================================


def test_unsafe_address_error_is_value_error() -> None:
    """Callers catching ValueError also catch the SSRF refusal."""
    with pytest.raises(ValueError, match="no host"):
        raise UnsafeAddressError("no host")
