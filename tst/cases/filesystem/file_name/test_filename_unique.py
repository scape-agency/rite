# =============================================================================
# Test: filename_unique
# =============================================================================

"""
Tests for rite.filesystem.file_name.filename_unique.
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
from rite.filesystem.file_name.filename_unique import filename_unique

# =============================================================================
# Test Functions
# =============================================================================


def test_free_name_returned() -> None:
    """A free name is returned unchanged."""
    assert filename_unique("new.txt", lambda name: False) == "new.txt"


def test_counter_added() -> None:
    """A counter goes before the extension."""
    taken = {"file.txt", "file_1.txt"}
    assert filename_unique("file.txt", taken.__contains__) == "file_2.txt"
    assert filename_unique("a/b", {"a/b"}.__contains__) == "a/b_1"


def test_counter_format() -> None:
    """A custom counter format is used; one without {count} raises."""
    taken = {"f.txt"}
    assert filename_unique(
        "f.txt", taken.__contains__, counter_format=" ({count})"
    ) == ("f (1).txt")
    with pytest.raises(ValueError, match="count"):
        filename_unique("f.txt", taken.__contains__, counter_format="_x")


def test_max_length() -> None:
    """The stem is shortened so the candidate fits."""
    taken = {"dir/abcdef.txt"}
    result = filename_unique(
        "dir/abcdef.txt", taken.__contains__, max_length=12
    )
    assert result == "dir/ab_1.txt"
    tiny = filename_unique(
        "abcdef.txt", {"abcdef.txt"}.__contains__, max_length=2
    )
    assert tiny == "a_1.txt"


def test_gives_up() -> None:
    """When every candidate is taken, FileExistsError is raised."""
    with pytest.raises(FileExistsError):
        filename_unique("x", lambda name: True, max_attempts=3)


def test_local_filesystem_default(tmp_path: Path) -> None:
    """By default the local filesystem is checked."""
    (tmp_path / "a.txt").write_text("x")
    assert filename_unique(str(tmp_path / "a.txt")) == str(
        tmp_path / "a_1.txt"
    )
