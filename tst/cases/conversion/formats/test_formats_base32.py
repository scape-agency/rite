# =============================================================================
# Test: formats_base32_encode / formats_base32_decode
# =============================================================================

"""
Tests for rite.conversion.formats.formats_base32_encode and
formats_base32_decode.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import os

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.formats.formats_base32_decode import (
    formats_base32_decode,
)
from rite.conversion.formats.formats_base32_encode import (
    formats_base32_encode,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_encode() -> None:
    """Encoding is upper case and unpadded by default."""
    assert formats_base32_encode(b"hello") == "NBSWY3DP"
    assert formats_base32_encode("hi") == "NBUQ"
    assert formats_base32_encode(b"hi", padding=True) == "NBUQ===="
    assert formats_base32_encode("é", "latin-1") == "5E"


def test_decode_padding_and_case() -> None:
    """Padding is optional and case is ignored."""
    assert formats_base32_decode("NBSWY3DP") == b"hello"
    assert formats_base32_decode("nbuq") == b"hi"
    assert formats_base32_decode("NBUQ====") == b"hi"
    assert formats_base32_decode(b"NBUQ") == b"hi"


def test_round_trip() -> None:
    """Random bytes survive a round trip."""
    for size in range(16):
        data = os.urandom(size)
        assert formats_base32_decode(formats_base32_encode(data)) == data


@pytest.mark.parametrize("text", ["NBSW1", "NB=UQ", "A", "!!!!", None])
def test_invalid(text: object) -> None:
    """Invalid input gives the default or raises in strict mode."""
    assert formats_base32_decode(text) is None  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="invalid base32"):
        formats_base32_decode(text, strict=True)  # type: ignore[arg-type]
