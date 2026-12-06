# =============================================================================
# Test: path_exists
# =============================================================================

"""
Tests for rite.filesystem.path.path_exists.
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
from rite.filesystem.path.path_exists import (
    path_exists,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_path_exists(tmp_path: Path) -> None:
    """Test path_exists() function."""
    # Create a test file
    test_file = tmp_path / "test.txt"
    test_file.write_text("test")

    # Test existing path
    assert path_exists(str(test_file)) is True
    assert path_exists(str(tmp_path)) is True

    # Test non-existing path
    assert path_exists(str(tmp_path / "nonexistent.txt")) is False


@pytest.mark.parametrize("path", ["a\x00b", "x" * 5000, "/" + "y" * 300])
def test_path_exists_unchecked_path(path: str) -> None:
    """A string that cannot be a path gives False, not an error."""
    assert path_exists(path) is False


@pytest.mark.parametrize("error", [OSError, PermissionError, ValueError])
def test_path_exists_error_gives_false(
    monkeypatch: pytest.MonkeyPatch, error: type[Exception]
) -> None:
    """Path.exists raising (Python 3.13 and older) gives False."""

    def boom(self: Path) -> bool:
        raise error("no")

    monkeypatch.setattr(Path, "exists", boom)
    assert path_exists("anything") is False
