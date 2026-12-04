# =============================================================================
# Test: create_spooled_temporary_file options
# =============================================================================

"""
Tests for the keyword options of rite.filesystem.file.file_spooled.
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

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.file.file_spooled import create_spooled_temporary_file

# =============================================================================
# Test Functions
# =============================================================================


def test_read_only_source(tmp_path: Path) -> None:
    """A read-only source file can be copied (opened with rb)."""
    source = tmp_path / "ro.bin"
    source.write_bytes(b"locked")
    os.chmod(source, 0o444)
    try:
        spooled = create_spooled_temporary_file(filepath=source)
        assert spooled.read() == b"locked"
        spooled.close()
    finally:
        os.chmod(source, 0o644)


def test_max_size_and_dir(tmp_path: Path) -> None:
    """max_size and tmp_dir control rolling over to disk."""
    spooled = create_spooled_temporary_file(
        fileobj=io.BytesIO(b"x" * 100),
        max_size=10,
        tmp_dir=tmp_path,
        chunk_size=7,
    )
    assert spooled._rolled  # type: ignore[attr-defined]
    assert spooled.read() == b"x" * 100
    spooled.close()


def test_fileobj_read_from_start() -> None:
    """A file object is copied from its start."""
    source = io.BytesIO(b"abcdef")
    source.read(3)
    spooled = create_spooled_temporary_file(fileobj=source)
    assert spooled.read() == b"abcdef"
    spooled.close()


def test_missing_path_raises(tmp_path: Path) -> None:
    """A missing source path raises FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        create_spooled_temporary_file(filepath=tmp_path / "missing")
