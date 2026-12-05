# =============================================================================
# Test: uncompress_file limits and names
# =============================================================================

"""
Tests for the size limit and suffix handling of
rite.filesystem.compress.gzip_uncompress.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import gzip
import io
from pathlib import Path

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.compress.gzip_compress import compress_file
from rite.filesystem.compress.gzip_uncompress import uncompress_file

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("a.gzip.tar.gz", "a.gzip.tar"),
        ("dir/b.gz.txt", "b.gz.txt"),
        ("c.gz.gz", "c.gz"),
        ("plain", "plain"),
    ],
)
def test_only_trailing_gz_removed(name: str, expected: str) -> None:
    """Only a trailing .gz of the basename is removed."""
    out, new_name = uncompress_file(io.BytesIO(gzip.compress(b"x")), name)
    assert new_name == expected
    assert out.read() == b"x"
    out.close()


def test_size_limit_stops_bomb() -> None:
    """Output above max_output_size raises."""
    bomb = io.BytesIO(gzip.compress(b"\x00" * 100_000))
    with pytest.raises(ValueError, match="exceeds 1000 bytes"):
        uncompress_file(bomb, "bomb.gz", max_output_size=1000, chunk_size=256)


def test_size_limit_exact_fits() -> None:
    """Output equal to the limit is accepted."""
    data = io.BytesIO(gzip.compress(b"a" * 50))
    out, _name = uncompress_file(data, "a.gz", max_output_size=50)
    assert out.read() == b"a" * 50
    out.close()


def test_bad_gzip_raises() -> None:
    """Non-gzip input raises BadGzipFile."""
    with pytest.raises(gzip.BadGzipFile):
        uncompress_file(io.BytesIO(b"not gzip data"), "x.gz")


def test_round_trip_with_spool_options(tmp_path: Path) -> None:
    """Spool options are passed through and output rolls to disk."""
    payload = b"0123456789" * 200
    packed, name = compress_file(
        io.BytesIO(payload),
        "p.bin",
        max_size=16,
        tmp_dir=tmp_path,
        chunk_size=64,
    )
    assert name == "p.bin.gz"
    out, new_name = uncompress_file(
        packed,
        name,
        max_size=16,
        tmp_dir=tmp_path,
        chunk_size=64,
    )
    assert new_name == "p.bin"
    assert out.read() == payload
    assert out._rolled  # type: ignore[attr-defined]
    out.close()
    packed.close()
