# =============================================================================
# Test: file_size_to_string
# =============================================================================

"""
Tests for rite.filesystem.file.file_size_to_string.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import io
from pathlib import Path

# Import | Local Modules
from rite.filesystem.file.file_size_to_string import file_size_to_string

# =============================================================================
# Helpers
# =============================================================================


class _Upload:
    """An upload-like object with a size attribute."""

    size = 3 * 1024 * 1024


# =============================================================================
# Test Functions
# =============================================================================


def test_bytes_are_whole() -> None:
    """Byte counts have no decimals."""
    assert file_size_to_string(io.BytesIO(b"x" * 12)) == "12 B"
    assert file_size_to_string(io.BytesIO(b"")) == "0 B"


def test_larger_units() -> None:
    """Larger units have two decimals by default."""
    assert file_size_to_string(io.BytesIO(b"x" * 2048)) == "2.00 KB"
    assert file_size_to_string(_Upload()) == "3.00 MB"
    assert file_size_to_string(_Upload(), precision=0) == "3 MB"


def test_position_kept(tmp_path: Path) -> None:
    """The file position is kept."""
    path = tmp_path / "f"
    path.write_bytes(b"x" * 1536)
    with path.open("rb") as handle:
        handle.seek(10)
        assert file_size_to_string(handle) == "1.50 KB"
        assert handle.tell() == 10


def test_unknown() -> None:
    """An object without a size gives the unknown text."""
    assert file_size_to_string(object()) == "Unknown size"
    assert file_size_to_string(object(), unknown="?") == "?"
