# =============================================================================
# Test: read_head_bytes (streams, paths, short reads)
# =============================================================================

"""
More tests for rite.filesystem.mimetype.mimetype_read_head_bytes.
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
from rite.filesystem.mimetype.mimetype_read_head_bytes import read_head_bytes

# =============================================================================
# Helpers
# =============================================================================


class _Trickle(io.RawIOBase):
    """A seekable stream that returns at most 3 bytes per read."""

    def __init__(self, data: bytes) -> None:
        self._buffer = io.BytesIO(data)

    def readable(self) -> bool:
        return True

    def seekable(self) -> bool:
        return True

    def readinto(self, buffer: Any) -> int:
        chunk = self._buffer.read(min(3, len(buffer)))
        buffer[: len(chunk)] = chunk
        return len(chunk)

    def seek(self, offset: int, whence: int = 0) -> int:
        return self._buffer.seek(offset, whence)

    def tell(self) -> int:
        return self._buffer.tell()


class _Peeker:
    """A non-seekable stream with peek."""

    def __init__(self, data: bytes, fail: bool = False) -> None:
        self._data = data
        self._fail = fail

    def read(self, n: int = -1) -> bytes:
        raise AssertionError("must not consume")

    def seekable(self) -> bool:
        return False

    def peek(self, n: int = 0) -> Any:
        if self._fail:
            raise OSError("closed")
        return memoryview(self._data)


class _BadSeekable:
    """Claims to be seekable but tell fails."""

    def read(self, n: int = -1) -> bytes:
        return b"x"

    def seekable(self) -> bool:
        return True

    def seek(self, *args: Any) -> int:
        return 0

    def tell(self) -> int:
        raise OSError("no tell")


class _SeekableRaises:
    """seekable() itself raises."""

    def read(self, n: int = -1) -> bytes:
        return b"x"

    def seekable(self) -> bool:
        raise ValueError("closed file")


class _ReadFails:
    """Read raises after seeking."""

    def __init__(self) -> None:
        self.position = 5

    def read(self, n: int = -1) -> bytes:
        raise OSError("read failed")

    def seek(self, position: int, whence: int = 0) -> int:
        self.position = position
        return position

    def tell(self) -> int:
        return self.position


class _RestoreFails(_ReadFails):
    """Read works but restoring the position fails."""

    def read(self, n: int = -1) -> bytes:
        return b"abc"[:n] if self.position == 0 else b""

    def seek(self, position: int, whence: int = 0) -> int:
        if position != 0:
            raise OSError("cannot restore")
        self.position = position
        return position


# =============================================================================
# Test Functions
# =============================================================================


def test_reads_from_start_and_restores_position() -> None:
    """By default the head is read from the start; position kept."""
    stream = io.BytesIO(b"abcdef")
    stream.read(2)
    assert read_head_bytes(stream, n=3) == b"abc"
    assert stream.tell() == 2


def test_from_current_position() -> None:
    """from_start=False reads from the current position."""
    stream = io.BytesIO(b"abcdef")
    stream.read(2)
    assert read_head_bytes(stream, n=3, from_start=False) == b"cde"
    assert stream.read() == b"cdef"


def test_short_reads_repeated() -> None:
    """Short reads are repeated until n bytes or the end."""
    stream = _Trickle(b"0123456789")
    assert read_head_bytes(stream, n=8) == b"01234567"
    assert read_head_bytes(stream, n=100) == b"0123456789"
    assert stream.tell() == 0


def test_str_is_not_a_path(tmp_path: Path) -> None:
    """A plain str is never opened as a path."""
    path = tmp_path / "secret.txt"
    path.write_bytes(b"secret")
    assert read_head_bytes(str(path), n=6) is None
    assert read_head_bytes(path, n=6) == b"secret"


def test_unreadable_path(tmp_path: Path) -> None:
    """A missing path or a folder gives None."""
    assert read_head_bytes(tmp_path / "missing") is None
    assert read_head_bytes(tmp_path) is None


def test_non_seekable_pipe_with_peek() -> None:
    """A buffered pipe is peeked without consuming."""
    read_fd, write_fd = os.pipe()
    os.write(write_fd, b"pipe data")
    os.close(write_fd)
    with os.fdopen(read_fd, "rb") as reader:
        assert read_head_bytes(reader, n=4) == b"pipe"
        assert reader.read() == b"pipe data"


def test_non_seekable_without_peek() -> None:
    """A raw pipe without peek gives None and is not consumed."""
    read_fd, write_fd = os.pipe()
    os.write(write_fd, b"raw")
    os.close(write_fd)
    with os.fdopen(read_fd, "rb", buffering=0) as reader:
        assert read_head_bytes(reader) is None
        assert reader.read() == b"raw"


def test_peek_variants() -> None:
    """peek results are cut to n; peek errors give None."""
    assert read_head_bytes(_Peeker(b"abcdef"), n=2) == b"ab"
    assert read_head_bytes(_Peeker(b"abc", fail=True)) is None


def test_text_stream_gives_none() -> None:
    """A text-mode stream gives None."""
    assert read_head_bytes(io.StringIO("text")) is None


def test_failures_give_none() -> None:
    """Failing tell, seekable or read give None."""
    assert read_head_bytes(_BadSeekable()) is None
    assert read_head_bytes(_SeekableRaises()) is None
    failing = _ReadFails()
    assert read_head_bytes(failing) is None
    assert failing.position == 5


def test_restore_failure_still_returns() -> None:
    """A failed position restore does not lose the head."""
    assert read_head_bytes(_RestoreFails(), n=3) == b"abc"


def test_zero_and_other_types() -> None:
    """n <= 0 gives b""; objects without read give None."""
    assert read_head_bytes(b"abc", n=0) == b""
    assert read_head_bytes(object()) is None
    assert read_head_bytes(12) is None


class _TellNotInt:
    """Seekable stream whose tell gives no int; falls back to peek."""

    def seekable(self) -> bool:
        return True

    def seek(self, offset: int) -> int:
        return offset

    def tell(self) -> None:
        return None

    def read(self, n: int = -1) -> bytes:
        return b"never"

    def peek(self, n: int = 0) -> bytes:
        return b"peeked"


def test_tell_not_int_uses_peek() -> None:
    """A non-int position skips the seek path and uses peek."""
    assert read_head_bytes(_TellNotInt(), n=4) == b"peek"


class _PeekText:
    """Non-seekable stream whose peek gives text, not bytes."""

    def read(self, n: int = -1) -> bytes:
        return b"never"

    def peek(self, n: int = 0) -> str:
        return "text"


def test_peek_non_bytes_gives_none() -> None:
    """A peek that gives no bytes yields None."""
    assert read_head_bytes(_PeekText()) is None
