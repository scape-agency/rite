# =============================================================================
# Test: formats_hex_decode strict mode
# =============================================================================

"""
Strict-mode tests for rite.conversion.formats.formats_hex_decode.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.formats.formats_hex_decode import formats_hex_decode

# =============================================================================
# Test Functions
# =============================================================================


def test_whitespace_and_case() -> None:
    """Any whitespace is ignored; case does not matter."""
    assert formats_hex_decode("68 65\t6C\n6c 6F") == b"hello"


@pytest.mark.parametrize("text", ["zz", "abc", None, 12])
def test_invalid(text: object) -> None:
    """Invalid input gives the default or raises in strict mode."""
    assert formats_hex_decode(text) is None  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="invalid hex"):
        formats_hex_decode(text, strict=True)  # type: ignore[arg-type]
