# =============================================================================
# Test: formats_text_decode
# =============================================================================

"""
Tests for rite.conversion.formats.formats_text_decode.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.conversion.formats.formats_text_decode import formats_text_decode

# =============================================================================
# Test Functions
# =============================================================================


def test_utf8_with_and_without_bom() -> None:
    """UTF-8 decodes with or without a byte order mark."""
    assert formats_text_decode(b"\xef\xbb\xbfcaf\xc3\xa9") == "café"
    assert formats_text_decode("café".encode()) == "café"
    assert formats_text_decode(bytearray(b"abc")) == "abc"
    assert formats_text_decode(memoryview(b"abc")) == "abc"


def test_cp1252_fallback() -> None:
    """Non-UTF-8 bytes fall back to Windows-1252."""
    assert formats_text_decode(b"caf\xe9 \x80") == "café €"


def test_replacement_fallback() -> None:
    """Bytes no encoding fits are replaced, never raised."""
    assert formats_text_decode(b"\x81\xff") == "\ufffd\ufffd"
    assert formats_text_decode(b"\xff", encodings=()) == "\ufffd"
    assert formats_text_decode(b"\xff", encodings=(), fallback="latin-1") == (
        "ÿ"
    )


def test_custom_encodings_and_text() -> None:
    """Custom encodings are tried in order; text is unchanged."""
    assert formats_text_decode(b"\xe9", encodings=("latin-1",)) == "é"
    assert formats_text_decode("already text") == "already text"
