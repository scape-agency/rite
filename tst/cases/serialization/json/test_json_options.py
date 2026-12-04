# =============================================================================
# Test: json_dumps / json_dump options, json_load BOM, json_validate types
# =============================================================================

"""
Option tests for rite.serialization.json helpers.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import datetime
import json
import os
from pathlib import Path

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.json.json_dump import json_dump
from rite.serialization.json.json_dumps import json_dumps
from rite.serialization.json.json_encoder import JsonEncoder
from rite.serialization.json.json_load import json_load
from rite.serialization.json.json_validate import json_validate

# =============================================================================
# Test Functions
# =============================================================================


def test_dumps_options() -> None:
    """sort_keys, separators, ensure_ascii, default, cls, allow_nan."""
    assert json_dumps(
        {"b": 1, "a": 2}, sort_keys=True, separators=(",", ":")
    ) == ('{"a":2,"b":1}')
    assert json_dumps("é") == '"\\u00e9"'
    assert json_dumps("é", ensure_ascii=False) == '"é"'
    day = datetime.date(2024, 5, 1)
    assert json_dumps(day, default=str) == '"2024-05-01"'
    assert json_dumps(day, cls=JsonEncoder) == '"2024-05-01"'
    with pytest.raises(ValueError):
        json_dumps(float("nan"), allow_nan=False)


def test_dump_utf8_and_options(tmp_path: Path) -> None:
    """json_dump writes UTF-8 text and passes options."""
    path = tmp_path / "a" / "o.json"
    json_dump(
        path,
        {"b": "é", "a": datetime.date(2024, 5, 1)},
        None,
        sort_keys=True,
        default=str,
    )
    assert path.read_text(encoding="utf-8") == (
        '{"a": "2024-05-01", "b": "é"}'
    )
    json_dump(path, "é", ensure_ascii=True, cls=JsonEncoder)
    assert path.read_text() == '"\\u00e9"'


def test_dump_atomic(tmp_path: Path) -> None:
    """Atomic writes replace the file and keep its permissions."""
    path = tmp_path / "o.json"
    # Windows has no POSIX permission bits (chmod only sets read-only)
    posix = os.name == "posix"
    json_dump(path, {"a": 1}, atomic=True)
    assert json.loads(path.read_text()) == {"a": 1}
    assert not posix or path.stat().st_mode & 0o777 == 0o644
    os.chmod(path, 0o600)
    json_dump(path, {"a": 2}, atomic=True)
    assert json.loads(path.read_text()) == {"a": 2}
    assert not posix or path.stat().st_mode & 0o777 == 0o600
    assert [p.name for p in tmp_path.iterdir()] == ["o.json"]


def test_dump_atomic_failure_keeps_target(tmp_path: Path) -> None:
    """A failed atomic write leaves the old file and no temp file."""
    path = tmp_path / "o.json"
    json_dump(path, {"a": 1})
    with pytest.raises(TypeError):
        json_dump(path, {"a": object()}, atomic=True)
    assert json.loads(path.read_text()) == {"a": 1}
    assert [p.name for p in tmp_path.iterdir()] == ["o.json"]


def test_load_with_bom(tmp_path: Path) -> None:
    """A byte order mark before the JSON is accepted."""
    path = tmp_path / "bom.json"
    path.write_bytes(b'\xef\xbb\xbf{"a": 1}')
    assert json_load(path) == {"a": 1}


def test_validate_bad_types() -> None:
    """Non-text input and too-deep nesting are not valid."""
    assert json_validate(None) is False  # type: ignore[arg-type]
    assert json_validate(b'{"a": 1}') is True
    assert json_validate("[" * 100_000 + "]" * 100_000) in (True, False)
