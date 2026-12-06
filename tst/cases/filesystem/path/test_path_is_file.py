# =============================================================================
# Test: path_is_file
# =============================================================================

"""
Tests for rite.filesystem.path.path_is_file.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from pathlib import Path

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.path.path_is_file import (
    path_is_file,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_path_is_file(tmp_path: Path) -> None:
    """Test path_is_file() function."""
    # Create test file and directory
    test_file = tmp_path / "test.txt"
    test_file.write_text("test")
    test_dir = tmp_path / "subdir"
    test_dir.mkdir()

    # Test file
    assert path_is_file(str(test_file)) is True

    # Test directory
    assert path_is_file(str(tmp_path)) is False
    assert path_is_file(str(test_dir)) is False

    # Test non-existing
    assert path_is_file(str(tmp_path / "nonexistent.txt")) is False


@pytest.mark.parametrize("path", ["a\x00b", "x" * 5000, "/" + "y" * 300])
def test_path_is_file_unchecked_path(path: str) -> None:
    """A string that cannot be a path gives False, not an error."""
    assert path_is_file(path) is False


@pytest.mark.parametrize("error", [OSError, PermissionError, ValueError])
def test_path_is_file_error_gives_false(
    monkeypatch: pytest.MonkeyPatch, error: type[Exception]
) -> None:
    """Path.is_file raising (Python 3.13 and older) gives False."""

    def boom(self: Path) -> bool:
        raise error("no")

    monkeypatch.setattr(Path, "is_file", boom)
    assert path_is_file("anything") is False
