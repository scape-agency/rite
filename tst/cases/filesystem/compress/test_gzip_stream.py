# =============================================================================
# Test: GzipStream
# =============================================================================

"""
Tests for rite.filesystem.compress.gzip_stream.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import gzip
import io

# Import | Local Modules
from rite.filesystem.compress.gzip_stream import GzipStream

# =============================================================================
# Test Functions
# =============================================================================


def test_round_trip() -> None:
    """Reading the stream gives a gzip of the source."""
    payload = bytes(range(256)) * 400
    stream = GzipStream(io.BytesIO(payload))
    assert stream.readable()
    assert gzip.decompress(stream.read()) == payload


def test_small_reads() -> None:
    """Many small reads give the same gzip bytes."""
    payload = b"hello world " * 1000
    stream = GzipStream(io.BytesIO(payload), level=1)
    chunks = []
    while chunk := stream.read(7):
        chunks.append(chunk)
    assert gzip.decompress(b"".join(chunks)) == payload
    assert stream.read(7) == b""


def test_empty_source() -> None:
    """An empty source gives a valid empty gzip."""
    assert gzip.decompress(GzipStream(io.BytesIO(b"")).read()) == b""


def test_text_source_encoded_as_utf8() -> None:
    """A text source is encoded as UTF-8."""
    stream = GzipStream(io.StringIO("café"))
    assert gzip.decompress(stream.read()) == "café".encode()


def test_readinto_memoryview() -> None:
    """readinto fills a memoryview buffer."""
    stream = GzipStream(io.BytesIO(b"abc"))
    buffer = bytearray(4096)
    count = stream.readinto(memoryview(buffer))
    assert gzip.decompress(bytes(buffer[:count])) == b"abc"
