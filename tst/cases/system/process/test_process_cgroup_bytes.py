# =============================================================================
# Test: process_cgroup_bytes
# =============================================================================

"""
Tests for rite.system.process.process_cgroup_bytes.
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
from rite.system.process import process_cgroup_bytes

# =============================================================================
# Tests
# =============================================================================


def test_first_readable_number_wins(tmp_path: Path) -> None:
    """'max', missing and junk files are skipped in order."""
    (tmp_path / "memory.max").write_text("max\n")
    (tmp_path / "memory").mkdir()
    (tmp_path / "memory" / "memory.limit_in_bytes").write_text("536870912\n")
    (tmp_path / "junk").write_text("١٢٣", encoding="utf-8")
    names = ("missing", "memory.max", "junk", "memory/memory.limit_in_bytes")
    assert process_cgroup_bytes(*names, root=tmp_path) == 536870912
    assert process_cgroup_bytes(*names, root=str(tmp_path)) == 536870912


def test_none_when_nothing_readable(tmp_path: Path) -> None:
    """No usable file gives None; so does no name at all."""
    (tmp_path / "memory.max").write_text("max")
    (tmp_path / "binary").write_bytes(b"\xff\xfe")
    assert process_cgroup_bytes("memory.max", "binary", root=tmp_path) is None
    assert process_cgroup_bytes(root=tmp_path) is None


def test_default_root_does_not_raise() -> None:
    """On a machine without cgroups the answer is None or a number."""
    value = process_cgroup_bytes("memory.current")
    assert value is None or value >= 0


@pytest.mark.parametrize("name", ["/etc/passwd", "../etc/passwd", "a/../../b"])
def test_refuses_escaping_names(tmp_path: Path, name: str) -> None:
    """Absolute names and '..' cannot leave the cgroup root."""
    with pytest.raises(ValueError, match="relative"):
        process_cgroup_bytes("memory.max", name, root=tmp_path)
