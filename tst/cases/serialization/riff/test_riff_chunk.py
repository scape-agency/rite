# =============================================================================
# Test: riff_chunk
# =============================================================================

"""
Tests for rite.serialization.riff.riff_chunk.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import importlib
import struct

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.riff.riff_chunk import riff_chunk

# =============================================================================
# Test Functions
# =============================================================================


riff_chunk_module = importlib.import_module(
    "rite.serialization.riff.riff_chunk"
)


def test_riff_chunk_layout() -> None:
    """FourCC, little-endian size without padding, data, pad byte."""
    assert riff_chunk(b"EXIF", b"abc") == (
        b"EXIF" + struct.pack("<I", 3) + b"abc\x00"
    )
    assert riff_chunk(b"XMP ", bytearray(b"ab")) == b"XMP \x02\x00\x00\x00ab"
    assert riff_chunk(b"VP8 ", memoryview(b"")) == b"VP8 \x00\x00\x00\x00"


@pytest.mark.parametrize(
    "fourcc", [b"VP8", b"VP8LX", "EXIF", b"EX\x00F", b"EX\x7fF", b"\xc9XIF"]
)
def test_riff_chunk_refuses_fourcc(fourcc: object) -> None:
    """A type that is not four printable ASCII characters raises."""
    with pytest.raises(ValueError, match="four printable ASCII"):
        riff_chunk(fourcc, b"")  # type: ignore[arg-type]


def test_riff_chunk_refuses_long_data(monkeypatch: pytest.MonkeyPatch) -> None:
    """Data over the 32-bit size raises ValueError."""
    monkeypatch.setattr(riff_chunk_module, "_MAX_LENGTH", 3)
    with pytest.raises(ValueError, match="longer than"):
        riff_chunk(b"EXIF", b"abcd")
