# =============================================================================
# Test: jsonl_read / jsonl_write
# =============================================================================

"""
Tests for rite.serialization.json.jsonl_read and jsonl_write.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import datetime
import json
from pathlib import Path

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.json.jsonl_read import jsonl_read
from rite.serialization.json.jsonl_write import jsonl_write

# =============================================================================
# Test Functions
# =============================================================================


def test_round_trip(tmp_path: Path) -> None:
    """Rows written are read back; folders are created."""
    path = tmp_path / "sub" / "rows.jsonl"
    rows = [{"b": 1, "a": "é"}, [1, 2], "text", None]
    assert jsonl_write(path, rows) == 4
    assert jsonl_read(path) == rows
    assert path.read_text(encoding="utf-8").splitlines()[0] == (
        '{"a": "é", "b": 1}'
    )


def test_default_and_options(tmp_path: Path) -> None:
    """Dates go through str; options control sorting and appending."""
    path = tmp_path / "r.jsonl"
    jsonl_write(path, [{"d": datetime.date(2024, 5, 1)}])
    assert jsonl_read(path) == [{"d": "2024-05-01"}]
    jsonl_write(path, [{"b": 1, "a": 2}], sort_keys=False, append=True)
    assert path.read_text().splitlines()[1] == '{"b": 1, "a": 2}'
    with pytest.raises(TypeError):
        jsonl_write(path, [datetime.date(2024, 5, 1)], default=None)


def test_read_skips_blank_and_bom(tmp_path: Path) -> None:
    """Blank lines and a byte order mark are fine."""
    path = tmp_path / "r.jsonl"
    path.write_bytes(b'\xef\xbb\xbf{"a": 1}\n\n  \n[2]\n')
    assert jsonl_read(path) == [{"a": 1}, [2]]


def test_read_invalid_lines(tmp_path: Path) -> None:
    """Invalid lines raise unless skipped."""
    path = tmp_path / "r.jsonl"
    path.write_text('{"a": 1}\nnot json\n{"b": 2}\n')
    with pytest.raises(json.JSONDecodeError):
        jsonl_read(path)
    assert jsonl_read(path, skip_invalid=True) == [{"a": 1}, {"b": 2}]
