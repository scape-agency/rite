# =============================================================================
# Test: file_age_seconds
# =============================================================================

"""
Tests for rite.filesystem.file.file_age_seconds.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
from pathlib import Path
import time

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.file.file_age_seconds import file_age_seconds

# =============================================================================
# Test Functions
# =============================================================================


def test_file_age_seconds(tmp_path: Path) -> None:
    """The seconds since the modification time."""
    path = tmp_path / "beat"
    path.write_text("x")
    stamp = time.time() - 100
    os.utime(path, (stamp, stamp))
    age = file_age_seconds(path)
    assert age is not None
    assert 99 <= age <= 110
    assert file_age_seconds(str(path)) == pytest.approx(age, abs=5)


def test_file_age_seconds_future(tmp_path: Path) -> None:
    """A modification time in the future gives 0.0."""
    path = tmp_path / "future"
    path.write_text("x")
    stamp = time.time() + 3600
    os.utime(path, (stamp, stamp))
    assert file_age_seconds(path) == 0.0


@pytest.mark.parametrize("name", ["missing", "a\x00b", "x" * 5000])
def test_file_age_seconds_unreadable(tmp_path: Path, name: str) -> None:
    """Missing files and impossible names give None."""
    assert file_age_seconds(os.path.join(tmp_path, name)) is None
