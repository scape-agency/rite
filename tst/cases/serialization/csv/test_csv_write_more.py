# =============================================================================
# Test: csv_write fieldnames, BOM and neutralising
# =============================================================================

"""
More tests for rite.serialization.csv.csv_write.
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
from rite.serialization.csv.csv_write import csv_write

# =============================================================================
# Test Functions
# =============================================================================


def test_columns_from_all_rows(tmp_path: Path) -> None:
    """Keys of later rows add columns; missing cells are empty."""
    path = tmp_path / "o.csv"
    csv_write(path, [{"a": 1}, {"b": 2, "a": 3}])
    assert path.read_text() == "a,b\n1,\n3,2\n"


def test_explicit_fieldnames(tmp_path: Path) -> None:
    """fieldnames set the order; an unknown key raises."""
    path = tmp_path / "o.csv"
    csv_write(path, [{"a": 1, "b": 2}], fieldnames=["b", "a"])
    assert path.read_text() == "b,a\n2,1\n"
    csv_write(path, [], fieldnames=["x"])
    assert path.read_text() == "x\n"
    with pytest.raises(ValueError):
        csv_write(path, [{"a": 1, "z": 2}], fieldnames=["a"])


def test_neutralised_by_default(tmp_path: Path) -> None:
    """Formula cells and headers are neutralised unless disabled."""
    path = tmp_path / "o.csv"
    csv_write(path, [{"=h": "=cmd", "n": -5, "s": "-5"}])
    assert path.read_text() == "'=h,n,s\n'=cmd,-5,'-5\n"
    csv_write(path, [{"s": "-5"}], keep_number_strings=True)
    assert path.read_text() == "s\n-5\n"
    csv_write(path, [{"=h": "=cmd"}], neutralise=False)
    assert path.read_text() == "=h\n=cmd\n"


def test_bom_and_encoding(tmp_path: Path) -> None:
    """bom writes a UTF-8 byte order mark."""
    path = tmp_path / "o.csv"
    csv_write(path, [{"a": "é"}], bom=True)
    assert path.read_bytes() == b"\xef\xbb\xbfa\r\n\xc3\xa9\r\n"
