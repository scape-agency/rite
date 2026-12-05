# =============================================================================
# Test: png_chunk
# =============================================================================

"""
Tests for rite.serialization.png.png_chunk.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import importlib
import struct
import zlib

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.png.png_chunk import png_chunk

# =============================================================================
# Test Functions
# =============================================================================


png_chunk_module = importlib.import_module("rite.serialization.png.png_chunk")


def test_png_chunk_iend() -> None:
    """The IEND chunk has its well-known bytes."""
    assert png_chunk(b"IEND", b"") == bytes.fromhex("0000000049454e44ae426082")


def test_png_chunk_layout() -> None:
    """Length, type, data, CRC of type and data."""
    body = bytearray(b"Comment\x00hello")
    chunk = png_chunk(b"tEXt", body)
    assert chunk[:4] == struct.pack(">I", len(body))
    assert chunk[4:8] == b"tEXt"
    assert chunk[8:-4] == body
    assert chunk[-4:] == struct.pack(">I", zlib.crc32(b"tEXt" + body))
    assert png_chunk(b"tEXt", memoryview(body)) == chunk


@pytest.mark.parametrize(
    "kind", [b"IHD", b"IHDRX", b"IH1R", "IHDR", b"\xc9HDR", b"IH R"]
)
def test_png_chunk_refuses_kind(kind: object) -> None:
    """A type that is not four ASCII letters raises ValueError."""
    with pytest.raises(ValueError, match="four ASCII letters"):
        png_chunk(kind, b"")  # type: ignore[arg-type]


def test_png_chunk_refuses_long_data(monkeypatch: pytest.MonkeyPatch) -> None:
    """Data over the PNG limit raises ValueError."""
    monkeypatch.setattr(png_chunk_module, "_MAX_LENGTH", 3)
    with pytest.raises(ValueError, match="longer than"):
        png_chunk(b"tEXt", b"abcd")
