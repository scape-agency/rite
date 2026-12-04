# =============================================================================
# Test: env_read_dotenv
# =============================================================================

"""
Tests for rite.system.environment.env_read_dotenv.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
from pathlib import Path

# Import | Libraries
import pytest

# Import | Local Modules
from rite.system.environment import env_read_dotenv

# =============================================================================
# Tests
# =============================================================================


def test_reads_first_file_with_key(tmp_path: Path) -> None:
    """The first file holding the key wins; others are skipped."""
    first = tmp_path / "a.env"
    second = tmp_path / "b.env"
    first.write_text("# comment\n\nOTHER=1\nnot a pair\n", encoding="utf-8")
    second.write_text("KEY = ' spaced value '\nKEY=later\n", encoding="utf-8")
    assert env_read_dotenv("KEY", [first, second]) == " spaced value "
    assert "KEY" not in os.environ


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ('KEY="quoted"', "quoted"),
        ("KEY='single'", "single"),
        ("KEY=\"mismatched'", "\"mismatched'"),
        ('KEY="', '"'),
        ("export KEY=exported", "exported"),
        ("KEY=a=b", "a=b"),
        ("KEY=", ""),
        ("KEY=zoë", "zoë"),
    ],
)
def test_value_forms(tmp_path: Path, line: str, expected: str) -> None:
    """Quotes, export prefix and '=' inside values."""
    path = tmp_path / ".env"
    path.write_text(line + "\n", encoding="utf-8")
    assert env_read_dotenv("KEY", [path]) == expected


def test_missing_unreadable_and_binary_files(tmp_path: Path) -> None:
    """Missing files, directories and non-UTF-8 files are skipped."""
    binary = tmp_path / "bin.env"
    binary.write_bytes(b"KEY=\xff\xfe\n")
    good = tmp_path / "good.env"
    good.write_text("KEY=ok\n", encoding="utf-8")
    paths = [tmp_path / "missing.env", tmp_path, binary, good]
    assert env_read_dotenv("KEY", paths) == "ok"
    assert env_read_dotenv("NOPE", paths, default="d") == "d"


def test_defaults_to_cwd(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Without paths the .env of the working directory is read."""
    (tmp_path / ".env").write_text("TOKEN=abc\n", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    assert env_read_dotenv("TOKEN") == "abc"
    assert env_read_dotenv("MISSING") == ""
