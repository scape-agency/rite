# =============================================================================
# Test: path_safe_join
# =============================================================================

"""
Tests for rite.filesystem.path.path_safe_join.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
from pathlib import Path, PurePosixPath

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.path.path_safe_join import path_safe_join

# =============================================================================
# Test Functions
# =============================================================================


def test_absolute_base_keeps_leading_slash() -> None:
    """An absolute base gives an absolute result."""
    assert path_safe_join("/var/data", "uploads", "file.txt") == (
        "/var/data/uploads/file.txt"
    )
    assert path_safe_join("/usr/", "local/bin") == "/usr/local/bin"
    assert path_safe_join("/", "etc/config") == "/etc/config"


def test_relative_base_stays_relative() -> None:
    """A relative base gives a relative result."""
    assert path_safe_join("media", "a/b.txt") == "media/a/b.txt"
    assert path_safe_join("", "a", "b") == "a/b"
    assert path_safe_join(".", "a") == "a"


def test_base_itself_gets_trailing_slash() -> None:
    """The base itself ends with a slash."""
    assert path_safe_join("/var/data", "") == "/var/data/"
    assert path_safe_join("/var/data") == "/var/data/"
    assert path_safe_join("/var/data", "sub", "..") == "/var/data/"
    assert path_safe_join("/var/data", ".", "./") == "/var/data/"
    assert path_safe_join("/") == "/"
    assert path_safe_join("") == ""


def test_trailing_slash_of_last_component_kept() -> None:
    """A last component ending in a slash keeps it."""
    assert path_safe_join("/data", "dir/") == "/data/dir/"
    assert path_safe_join("", "dir/") == "dir/"
    assert path_safe_join("/data", "dir/", "f") == "/data/dir/f"


def test_normalises_inner_dots() -> None:
    """Inner dot segments that stay inside are normalised."""
    assert path_safe_join("/opt", "a/./b//c/../d") == "/opt/a/b/d"
    assert path_safe_join("/opt", "app.v1", "..data") == "/opt/app.v1/..data"
    assert path_safe_join("/home", "my documents", "f n.txt") == (
        "/home/my documents/f n.txt"
    )


@pytest.mark.parametrize(
    ("base", "components"),
    [
        ("/var/data", ("../etc/passwd",)),
        ("/home/user", ("../../etc/passwd",)),
        ("", ("../etc",)),
        ("/", ("../etc",)),
        ("/x", ("a/../../b",)),
        ("/x", ("a", "..", "..", "x")),
        ("/x", ("/etc/passwd",)),
        ("/x", ("/x/inside",)),
        ("", ("/abs",)),
    ],
)
def test_traversal_refused(base: str, components: tuple[str, ...]) -> None:
    """Any climb above the base or absolute component raises."""
    with pytest.raises(ValueError, match="outside of the base path"):
        path_safe_join(base, *components)


@pytest.mark.parametrize("component", ["a\\..\\b", "a\x00b", "..\\x"])
def test_unsafe_characters_refused(component: str) -> None:
    """Backslashes and NUL bytes in components raise."""
    with pytest.raises(ValueError, match="unsafe path component"):
        path_safe_join("/x", component)


def test_nul_in_base_refused() -> None:
    """A NUL byte in the base raises."""
    with pytest.raises(ValueError, match="NUL"):
        path_safe_join("/x\x00", "a")


def test_non_string_components() -> None:
    """Components are converted; path objects are accepted."""
    assert path_safe_join("/x", 1, PurePosixPath("a/b")) == "/x/1/a/b"
    assert path_safe_join(Path("/x"), "y") == "/x/y"


def test_pathlike_component() -> None:
    """Other os.PathLike objects go through os.fspath."""

    class _Like:
        def __fspath__(self) -> str:
            return "a/b"

    assert path_safe_join("/x", _Like()) == "/x/a/b"


def test_resolve_symlinks_inside(tmp_path: Path) -> None:
    """With resolve_symlinks the real path is returned when inside."""
    (tmp_path / "sub").mkdir()
    result = path_safe_join(str(tmp_path), "sub", resolve_symlinks=True)
    assert result == os.path.realpath(tmp_path / "sub")
    assert path_safe_join(
        str(tmp_path), resolve_symlinks=True
    ) == os.path.realpath(tmp_path)


def test_resolve_symlinks_escape_refused(tmp_path: Path) -> None:
    """A symlink leading out of the base raises with resolve_symlinks."""
    base = tmp_path / "base"
    base.mkdir()
    outside = tmp_path / "outside"
    outside.mkdir()
    (base / "link").symlink_to(outside)
    assert path_safe_join(str(base), "link/x") == f"{base}/link/x"
    with pytest.raises(ValueError, match="outside of the base path"):
        path_safe_join(str(base), "link", "x", resolve_symlinks=True)


def test_resolve_symlinks_relative_base(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """An empty base resolves against the working folder."""
    monkeypatch.chdir(tmp_path)
    assert path_safe_join("", "a", resolve_symlinks=True) == os.path.realpath(
        tmp_path / "a"
    )
