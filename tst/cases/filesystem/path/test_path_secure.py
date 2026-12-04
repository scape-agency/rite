# =============================================================================
# Test: path_secure
# =============================================================================

"""
Tests for rite.filesystem.path.path_secure.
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
from rite.filesystem.path.path_secure import path_secure

# =============================================================================
# Test Functions
# =============================================================================


def test_keeps_subfolders(tmp_path: Path) -> None:
    """Subfolders of the user path are kept."""
    base = tmp_path.resolve()
    assert path_secure(tmp_path, "a/b/c.txt") == str(base / "a/b/c.txt")


@pytest.mark.parametrize(
    ("user_path", "expected"),
    [
        ("../../etc/passwd", "etc/passwd"),
        ("/etc/passwd", "etc/passwd"),
        ("a/../b.txt", "b.txt"),
        ("a/../../../b.txt", "b.txt"),
        ("..\\..\\win\\x.ini", "win/x.ini"),
        ("C:\\Windows\\x", "Windows/x"),
        ("./a/./b", "a/b"),
        ("//a//b//", "a/b"),
    ],
)
def test_traversal_is_cleaned(
    tmp_path: Path,
    user_path: str,
    expected: str,
) -> None:
    """Traversal is cleaned, never followed above the base."""
    assert path_secure(tmp_path, user_path) == str(
        tmp_path.resolve() / expected
    )


def test_empty_gives_base(tmp_path: Path) -> None:
    """An empty or dots-only user path gives the base."""
    base = str(tmp_path.resolve())
    assert path_secure(tmp_path, "") == base
    assert path_secure(str(tmp_path) + "/", "../..") == base


def test_nul_refused(tmp_path: Path) -> None:
    """A NUL byte raises."""
    with pytest.raises(ValueError, match="NUL"):
        path_secure(tmp_path, "a\x00b")


def test_symlink_escape_refused(tmp_path: Path) -> None:
    """A symlink inside the base pointing outside raises."""
    base = tmp_path / "base"
    base.mkdir()
    (base / "link").symlink_to(tmp_path)
    with pytest.raises(ValueError, match="outside of the base path"):
        path_secure(base, "link/secret")


def test_accepts_path_objects(tmp_path: Path) -> None:
    """Path objects work for both arguments."""
    assert path_secure(tmp_path, Path("x")) == str(tmp_path.resolve() / "x")
