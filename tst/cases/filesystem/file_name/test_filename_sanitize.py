# =============================================================================
# Test: filename_sanitize
# =============================================================================

"""
Tests for rite.filesystem.file_name.filename_sanitize.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.file_name.filename_sanitize import filename_sanitize

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("report.pdf", "report.pdf"),
        ("my file (copy).txt", "my_file_copy.txt"),
        ("résumé.docx", "resume.docx"),
        ("Ærø ﬁle.txt", "r_file.txt"),
        ("file:name?.txt", "filename.txt"),
        ("a\x00b\nc.txt", "ab_c.txt"),
        ("tab\tname", "tab_name"),
        ("../../etc/passwd", "etcpasswd"),
        ("..\\..\\boot.ini", "boot.ini"),
        (".env", ".env"),
        ("..env", "env"),
        (".hidden file", ".hidden_file"),
        ("日本.txt", "file.txt"),
        ("日本語", "file"),
        ("", "file"),
        (".", "file"),
        ("..", "file"),
        ("...", "file"),
        ("name.", "name"),
        ("name. . ", "name._"),
        ("  report.pdf  ", "report.pdf"),
        ("con", "_con"),
        ("NUL.txt", "_NUL.txt"),
        ("com1.tar.gz", "_com1.tar.gz"),
        ("console.txt", "console.txt"),
        ("__init__.py", "__init__.py"),
    ],
)
def test_defaults(name: str, expected: str) -> None:
    """Default sanitising transliterates, removes and keeps dotfiles."""
    assert filename_sanitize(name) == expected


def test_replacement_and_space_options() -> None:
    """Runs of invalid characters become the replacement."""
    assert filename_sanitize("a:?b.txt", replacement="-") == "a-b.txt"
    assert (
        filename_sanitize("a  b", replacement="-", space_replacement=None)
        == "a-b"
    )
    assert filename_sanitize("a b", space_replacement="") == "ab"


def test_lowercase_fallback_suffix() -> None:
    """lowercase, fallback and suffix options."""
    assert filename_sanitize("Résumé.PDF", lowercase=True) == "resume.pdf"
    assert filename_sanitize("日本", fallback="unnamed") == "unnamed"
    assert filename_sanitize("日本.txt", fallback="unnamed") == "unnamed.txt"
    assert filename_sanitize("export", suffix=".csv") == "export.csv"
    assert filename_sanitize("data.CSV", suffix=".csv") == "data.CSV"
    assert filename_sanitize("", fallback="export", suffix=".csv") == (
        "export.csv"
    )


def test_truncation_keeps_extension() -> None:
    """Truncation shortens the stem and keeps the extension."""
    result = filename_sanitize("a" * 300 + ".txt")
    assert len(result) == 255
    assert result.endswith(".txt")
    assert filename_sanitize("abcdef.txt", max_length=8) == "abcd.txt"
    assert filename_sanitize("abcdefgh", max_length=3) == "abc"
    assert filename_sanitize("a" * 10, max_length=None) == "a" * 10


def test_truncation_never_ends_in_dot() -> None:
    """A cut that leaves a trailing dot is cleaned; empty becomes fallback."""
    assert filename_sanitize("ab.cdefghijkl", max_length=3) == "ab"
    assert filename_sanitize(".abcdef", max_length=1) == "f"
    assert filename_sanitize("x", max_length=0) == ""


def test_ascii_only_false_keeps_letters() -> None:
    """ascii_only=False keeps letters and drops control/format characters."""
    assert filename_sanitize("résumé final.pdf", ascii_only=False) == (
        "résumé_final.pdf"
    )
    assert filename_sanitize("日本.txt", ascii_only=False) == "日本.txt"
    assert filename_sanitize("a‮b\x85c\x00.txt", ascii_only=False) == (
        "abc.txt"
    )
    assert filename_sanitize("é.txt", ascii_only=False) == "é.txt"
    assert filename_sanitize("CON.txt", ascii_only=False) == "_CON.txt"
