# =============================================================================
# Test: csv_read BOM, newlines and sniffing
# =============================================================================

"""
More tests for rite.serialization.csv.csv_read.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from pathlib import Path

# Import | Local Modules
from rite.serialization.csv.csv_read import csv_read

# =============================================================================
# Test Functions
# =============================================================================


def test_bom_stripped(tmp_path: Path) -> None:
    """An Excel byte order mark does not end up in the first header."""
    path = tmp_path / "excel.csv"
    path.write_bytes("\ufeffname,age\r\nAnn,3\r\n".encode())
    assert csv_read(path) == [{"name": "Ann", "age": "3"}]


def test_quoted_crlf_kept(tmp_path: Path) -> None:
    """Quoted CRLF line breaks survive (newline="")."""
    path = tmp_path / "multi.csv"
    path.write_bytes(b'a,b\r\n"x\r\ny",2\r\n')
    assert csv_read(path) == [{"a": "x\r\ny", "b": "2"}]


def test_sniffed_delimiter(tmp_path: Path) -> None:
    """delimiter=None sniffs the dialect."""
    path = tmp_path / "semi.csv"
    path.write_text("a;b\n1;2\n", encoding="utf-8")
    assert csv_read(path, delimiter=None) == [{"a": "1", "b": "2"}]


def test_encoding(tmp_path: Path) -> None:
    """Another encoding can be given."""
    path = tmp_path / "latin.csv"
    path.write_bytes("näme\nä\n".encode("latin-1"))
    assert csv_read(path, encoding="latin-1") == [{"näme": "ä"}]
