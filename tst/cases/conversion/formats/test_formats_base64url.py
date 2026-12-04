# =============================================================================
# Test: formats_base64url_encode / formats_base64url_decode
# =============================================================================

"""
Tests for rite.conversion.formats.formats_base64url_encode and
formats_base64url_decode.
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
from rite.conversion.formats.formats_base64url_decode import (
    formats_base64url_decode,
)
from rite.conversion.formats.formats_base64url_encode import (
    formats_base64url_encode,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_encode() -> None:
    """Encoding is URL-safe and unpadded by default."""
    assert formats_base64url_encode(b"hello world!") == "aGVsbG8gd29ybGQh"
    assert formats_base64url_encode(b"\xfb\xff") == "-_8"
    assert formats_base64url_encode(b"\xfb\xff", padding=True) == "-_8="
    assert formats_base64url_encode("é") == "w6k"
    assert formats_base64url_encode("é", "latin-1") == "6Q"
    assert formats_base64url_encode(b"") == ""


def test_round_trip() -> None:
    """Random bytes survive a round trip, padded or not."""
    for size in range(20):
        data = os.urandom(size)
        assert formats_base64url_decode(formats_base64url_encode(data)) == data
        padded = formats_base64url_encode(data, padding=True)
        assert formats_base64url_decode(padded) == data


@pytest.mark.parametrize(
    "text",
    ["a+b/", "aGVs bG8", "a", "-_8==", "-_=8", "abcde=", "é", b"\xff"],
)
def test_invalid(text: str | bytes) -> None:
    """Other characters, bad lengths and bad padding are refused."""
    assert formats_base64url_decode(text) is None
    assert formats_base64url_decode(text, b"") == b""
    with pytest.raises(ValueError, match="invalid base64url"):
        formats_base64url_decode(text, strict=True)


def test_bytes_and_non_text() -> None:
    """ASCII bytes decode; non-text input is invalid."""
    assert formats_base64url_decode(b"-_8") == b"\xfb\xff"
    assert formats_base64url_decode(None) is None  # type: ignore[arg-type]
