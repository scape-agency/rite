# =============================================================================
# Test: path_confine
# =============================================================================

"""
Tests for rite.filesystem.path.path_confine.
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
from rite.filesystem.path.path_confine import path_confine

# =============================================================================
# Test Functions
# =============================================================================


def test_relative_path_inside_first_root(tmp_path: Path) -> None:
    """A relative path resolves against the first root."""
    root = tmp_path.resolve()
    assert path_confine("a/b.txt", tmp_path) == root / "a/b.txt"
    assert path_confine("a/../b", str(tmp_path)) == root / "b"
    assert path_confine("", tmp_path) == root
    assert path_confine(".", tmp_path) == root


def test_absolute_path_in_any_root(tmp_path: Path) -> None:
    """An absolute path may lie in any of the roots."""
    first = tmp_path / "one"
    second = tmp_path / "two"
    first.mkdir()
    second.mkdir()
    target = second.resolve() / "f.txt"
    assert path_confine(target, [first, second]) == target
    assert path_confine(str(second), (first, second)) == second.resolve()


@pytest.mark.parametrize(
    "path",
    ["../etc/passwd", "a/../../x", "/etc/passwd"],
)
def test_outside_refused(tmp_path: Path, path: str) -> None:
    """Paths outside every root raise."""
    with pytest.raises(ValueError, match="outside the allowed roots"):
        path_confine(path, tmp_path / "root")


def test_sibling_prefix_is_outside(tmp_path: Path) -> None:
    """A sibling sharing the root's name prefix is outside."""
    (tmp_path / "root").mkdir()
    with pytest.raises(ValueError, match="outside"):
        path_confine(tmp_path / "root2" / "x", tmp_path / "root")


def test_allow_absolute_false(tmp_path: Path) -> None:
    """Absolute paths can be refused outright."""
    with pytest.raises(ValueError, match="is absolute"):
        path_confine(tmp_path / "x", tmp_path, allow_absolute=False)


def test_symlink_escape_refused(tmp_path: Path) -> None:
    """A symlink leading out of the root raises."""
    root = tmp_path / "root"
    root.mkdir()
    (root / "link").symlink_to(tmp_path)
    with pytest.raises(ValueError, match="outside"):
        path_confine("link/x", root)


def test_no_roots_and_nul(tmp_path: Path) -> None:
    """No root, or a NUL byte, raises."""
    with pytest.raises(ValueError, match="no root"):
        path_confine("a", [])
    with pytest.raises(ValueError, match="NUL"):
        path_confine("a\x00", tmp_path)


def test_tilde_is_literal(tmp_path: Path) -> None:
    """``~`` is not expanded."""
    assert path_confine("~/x", tmp_path) == tmp_path.resolve() / "~/x"
