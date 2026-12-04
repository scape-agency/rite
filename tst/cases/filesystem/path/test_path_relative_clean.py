# =============================================================================
# Test: path_relative_clean
# =============================================================================

"""
Tests for rite.filesystem.path.path_relative_clean.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from pathlib import PurePosixPath

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.path.path_relative_clean import path_relative_clean

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("path/to/file.txt", "path/to/file.txt"),
        ("./file.txt", "file.txt"),
        ("C:\\folder\\file.txt", "C:/folder/file.txt"),
        ("/root/path/", "root/path"),
        ("a//b/./c/../d", "a/b/d"),
        ("...", "..."),
        ("a/..b", "a/..b"),
        (PurePosixPath("x/y"), "x/y"),
    ],
)
def test_normalises(name: str, expected: str) -> None:
    """Keys are normalised."""
    assert path_relative_clean(name) == expected


@pytest.mark.parametrize("name", ["", ".", "/", "./", "a/.."])
def test_empty(name: str) -> None:
    """Keys that normalise to nothing give "" or raise."""
    assert path_relative_clean(name) == ""
    with pytest.raises(ValueError, match="empty"):
        path_relative_clean(name, allow_empty=False)


@pytest.mark.parametrize(
    "name",
    ["..", "../etc/passwd", "a/../../b", "..\\x", "/../x"],
)
def test_traversal_refused(name: str) -> None:
    """Keys escaping the root raise."""
    with pytest.raises(ValueError, match="traversal"):
        path_relative_clean(name)


def test_strict_options() -> None:
    """Backslashes and absolute keys can be refused."""
    with pytest.raises(ValueError, match="backslash"):
        path_relative_clean("a\\b", convert_backslashes=False)
    with pytest.raises(ValueError, match="absolute"):
        path_relative_clean("/a", strip_leading_slash=False)
    assert path_relative_clean("a/b", strip_leading_slash=False) == "a/b"


def test_nul_refused() -> None:
    """NUL bytes always raise."""
    with pytest.raises(ValueError, match="NUL"):
        path_relative_clean("a\x00b")
