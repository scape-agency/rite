# =============================================================================
# Test: http_validators_from_stat
# =============================================================================

"""
Tests for rite.net.http.http_validators_from_stat.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timezone
import os
from pathlib import Path

# Import | Local Modules
from rite.net.http.http_validators_from_stat import http_validators_from_stat

# =============================================================================
# Test Functions
# =============================================================================


def test_http_validators_from_stat(tmp_path: Path) -> None:
    """A quoted ETag and Last-Modified in whole seconds, UTC."""
    path = tmp_path / "a.txt"
    path.write_text("hello")
    os.utime(path, ns=(0, 1_700_000_000_987_654_321))
    etag, modified = http_validators_from_stat(path.stat())
    assert etag.startswith('"') and etag.endswith('"') and len(etag) == 42
    assert modified == datetime(2023, 11, 14, 22, 13, 20, tzinfo=timezone.utc)
    assert http_validators_from_stat(path.stat()) == (etag, modified)


def test_http_validators_from_stat_changes_with_file(tmp_path: Path) -> None:
    """A new size or time gives a new ETag."""
    path = tmp_path / "a.txt"
    path.write_text("hello")
    os.utime(path, ns=(0, 1_000_000_000))
    first, _ = http_validators_from_stat(path.stat())
    path.write_text("hello!")
    os.utime(path, ns=(0, 1_000_000_000))
    second, _ = http_validators_from_stat(path.stat())
    # One microsecond: NTFS keeps times in 100 ns steps, so 1 ns is lost.
    os.utime(path, ns=(0, 1_000_001_000))
    third, _ = http_validators_from_stat(path.stat())
    assert len({first, second, third}) == 3


def test_http_validators_from_stat_before_1970(tmp_path: Path) -> None:
    """A time before the epoch works on every platform."""
    path = tmp_path / "old.txt"
    path.write_text("x")
    os.utime(path, ns=(0, -1_500_000_000))
    _, modified = http_validators_from_stat(path.stat())
    assert modified == datetime(1969, 12, 31, 23, 59, 58, tzinfo=timezone.utc)
