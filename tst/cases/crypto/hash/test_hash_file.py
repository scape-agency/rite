# =============================================================================
# Test: hash_file
# =============================================================================

"""
Tests for rite.crypto.hash.hash_file.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import hashlib
import io
from pathlib import Path

# Import | Libraries
import pytest

# Import | Local Modules
from rite.crypto.hash.hash_file import hash_file

# =============================================================================
# Test Functions
# =============================================================================


def test_path_str_and_pathlike(tmp_path: Path) -> None:
    """A str path and a Path give the same digest."""
    target = tmp_path / "data.bin"
    target.write_bytes(b"hello" * 1000)
    expected = hashlib.sha256(b"hello" * 1000).hexdigest()
    assert hash_file(target) == expected
    assert hash_file(str(target)) == expected


def test_small_chunks(tmp_path: Path) -> None:
    """The digest does not depend on the chunk size."""
    target = tmp_path / "data.bin"
    target.write_bytes(bytes(range(256)) * 10)
    assert hash_file(target, chunk_size=7) == hash_file(target)


def test_empty_file(tmp_path: Path) -> None:
    """An empty file gives the digest of nothing."""
    target = tmp_path / "empty"
    target.write_bytes(b"")
    assert hash_file(target, "md5") == hashlib.md5(b"").hexdigest()


def test_file_object_from_position_left_open() -> None:
    """A file object is read from its position and not closed."""
    handle = io.BytesIO(b"skip-hello")
    handle.seek(5)
    assert (
        hash_file(handle, chunk_size=2) == hashlib.sha256(b"hello").hexdigest()
    )
    assert not handle.closed


def test_text_file_object_refused() -> None:
    """A text-mode file raises TypeError, also when empty."""
    with pytest.raises(TypeError):
        hash_file(io.StringIO("hello"))  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        hash_file(io.StringIO(""))  # type: ignore[arg-type]


@pytest.mark.parametrize("size", [0, -1])
def test_bad_chunk_size(size: int) -> None:
    """A chunk size below 1 raises ValueError."""
    with pytest.raises(ValueError):
        hash_file(io.BytesIO(b"x"), chunk_size=size)


def test_bad_algorithm() -> None:
    """An unsupported algorithm raises before the file is opened."""
    with pytest.raises(ValueError):
        hash_file("/does/not/exist", "shake_128")


def test_missing_file(tmp_path: Path) -> None:
    """A missing path raises OSError."""
    with pytest.raises(OSError):
        hash_file(tmp_path / "missing")
