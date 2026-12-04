# =============================================================================
# Test: zlib_inflate_bounded
# =============================================================================

"""
Tests for rite.filesystem.compress.zlib_inflate_bounded.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import gzip
import zlib

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.compress.zlib_inflate_bounded import (
    zlib_inflate_bounded,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_small_stream_inflated_whole() -> None:
    """A stream under the limit is inflated whole."""
    assert zlib_inflate_bounded(zlib.compress(b"hello"), 100) == b"hello"
    assert zlib_inflate_bounded(zlib.compress(b"hello"), 5, strict=True) == (
        b"hello"
    )


def test_bomb_is_cut() -> None:
    """A large stream is cut at the limit by default."""
    bomb = zlib.compress(b"\x00" * 10_000_000)
    assert zlib_inflate_bounded(bomb, 1024) == b"\x00" * 1024


def test_bomb_strict_raises() -> None:
    """In strict mode a larger stream raises."""
    with pytest.raises(ValueError, match="exceeds 10 bytes"):
        zlib_inflate_bounded(zlib.compress(b"a" * 11), 10, strict=True)


def test_wbits_raw_and_gzip() -> None:
    """Raw deflate and gzip need the matching window bits."""
    raw = zlib.compressobj(wbits=-15)
    deflated = raw.compress(b"raw") + raw.flush()
    assert zlib_inflate_bounded(deflated, 10, wbits=-15) == b"raw"
    assert zlib_inflate_bounded(gzip.compress(b"gz"), 10, wbits=31) == b"gz"


def test_zero_and_negative_limit() -> None:
    """A zero limit gives nothing; a negative one raises."""
    assert zlib_inflate_bounded(zlib.compress(b"x"), 0) == b""
    with pytest.raises(ValueError, match="negative"):
        zlib_inflate_bounded(b"", -1)


def test_corrupt_data_raises_zlib_error() -> None:
    """Corrupt data raises zlib.error."""
    with pytest.raises(zlib.error):
        zlib_inflate_bounded(b"not zlib", 100)
