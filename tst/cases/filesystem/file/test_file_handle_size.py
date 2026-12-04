# =============================================================================
# Test: file_handle_size
# =============================================================================

"""
Tests for rite.filesystem.file.file_handle_size.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import io
import os
from pathlib import Path
from typing import Any

# Import | Local Modules
from rite.filesystem.file.file_handle_size import file_handle_size

# =============================================================================
# Helpers
# =============================================================================


class _Sized:
    """An object with only a size attribute."""

    def __init__(self, size: Any) -> None:
        self.size = size


class _NoSeek:
    """A stream that cannot seek but has a descriptor."""

    def __init__(self, fileno: int) -> None:
        self._fileno = fileno

    def tell(self) -> int:
        raise io.UnsupportedOperation("tell")

    def fileno(self) -> int:
        return self._fileno


class _SeekReturnsNone:
    """A stream whose seek returns None (older file-likes)."""

    def __init__(self, data: bytes) -> None:
        self._buffer = io.BytesIO(data)

    def tell(self) -> int:
        return self._buffer.tell()

    def seek(self, *args: Any) -> None:
        self._buffer.seek(*args)


class _SeekFails:
    """A stream whose end seek fails, and restore too."""

    def tell(self) -> int:
        return 0

    def seek(self, *args: Any) -> int:
        raise OSError("no seek")


# =============================================================================
# Test Functions
# =============================================================================


def test_size_attribute_wins() -> None:
    """An integer size attribute is used."""
    assert file_handle_size(_Sized(42)) == 42


def test_bad_size_attribute_ignored() -> None:
    """A non-integer or bool size attribute is ignored."""
    assert file_handle_size(_Sized("12")) is None
    assert file_handle_size(_Sized(True)) is None


def test_seek_keeps_position() -> None:
    """Seeking finds the size and keeps the position."""
    stream = io.BytesIO(b"hello world")
    stream.seek(3)
    assert file_handle_size(stream) == 11
    assert stream.tell() == 3
    assert file_handle_size(stream, remaining=True) == 8
    assert stream.tell() == 3


def test_seek_returning_none() -> None:
    """A seek that returns None falls back to tell."""
    assert file_handle_size(_SeekReturnsNone(b"abcd")) == 4


def test_fstat_fallback(tmp_path: Path) -> None:
    """A non-seekable regular file is measured with fstat."""
    path = tmp_path / "f.bin"
    path.write_bytes(b"12345")
    with path.open("rb") as handle:
        assert file_handle_size(_NoSeek(handle.fileno())) == 5
        assert file_handle_size(_NoSeek(handle.fileno()), remaining=True) is (
            None
        )


def test_pipe_is_unknown() -> None:
    """A pipe has no size."""
    read_fd, write_fd = os.pipe()
    try:
        with os.fdopen(read_fd, "rb", buffering=0) as reader:
            assert file_handle_size(reader) is None
    finally:
        os.close(write_fd)


def test_unknown() -> None:
    """Objects without size, seek or descriptor give None."""
    assert file_handle_size(object()) is None
    assert file_handle_size(_SeekFails()) is None
