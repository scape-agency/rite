# =============================================================================
# Test: process_rss_mb
# =============================================================================

"""
Tests for rite.system.process.process_rss_mb.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import builtins
import importlib
from pathlib import Path
import sys
import types

# Import | Libraries
import pytest

# Import | Local Modules
from rite.system.process import process_rss_mb

MODULE = importlib.import_module("rite.system.process.process_rss_mb")

# =============================================================================
# Tests
# =============================================================================


def test_reads_vmrss_from_status_file(tmp_path: Path) -> None:
    """VmRSS in kB becomes whole MiB."""
    status = tmp_path / "status"
    status.write_text("Name:\tpython\nVmRSS:\t  20480 kB\nThreads: 1\n")
    assert process_rss_mb(status) == 20
    assert process_rss_mb(str(status)) == 20


@pytest.mark.parametrize(
    "text",
    ["Name: kthread\n", "VmRSS:\n", "VmRSS: lots kB\n", "VmRSS: ²³ kB\n"],
)
def test_explicit_status_without_value_is_none(
    tmp_path: Path, text: str
) -> None:
    """A kernel thread or malformed line gives None, no fallback."""
    status = tmp_path / "status"
    status.write_text(text)
    assert process_rss_mb(status) is None


def test_explicit_missing_file_is_none(tmp_path: Path) -> None:
    """A process that ended (no status file) gives None."""
    assert process_rss_mb(tmp_path / "gone") is None


def _fake_resource(maxrss: int) -> types.SimpleNamespace:
    """A stand-in for the resource module."""
    usage = types.SimpleNamespace(ru_maxrss=maxrss)
    return types.SimpleNamespace(RUSAGE_SELF=0, getrusage=lambda _who: usage)


@pytest.mark.parametrize(
    ("platform", "maxrss", "expected"),
    [("darwin", 50 * 1024 * 1024, 50), ("linux", 30 * 1024, 30)],
)
def test_fallback_units_per_platform(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    platform: str,
    maxrss: int,
    expected: int,
) -> None:
    """ru_maxrss is bytes on macOS and KiB elsewhere."""
    monkeypatch.setattr(MODULE, "_PROC_SELF_STATUS", tmp_path / "none")
    monkeypatch.setattr(sys, "platform", platform)
    monkeypatch.setitem(sys.modules, "resource", _fake_resource(maxrss))
    assert process_rss_mb() == expected


def test_fallback_without_resource_module(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """Windows has no resource module: None."""
    monkeypatch.setattr(MODULE, "_PROC_SELF_STATUS", tmp_path / "none")
    real_import = builtins.__import__

    def no_resource(name: str, *args: object, **kwargs: object) -> object:
        if name == "resource":
            raise ImportError("no resource")
        return real_import(name, *args, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(builtins, "__import__", no_resource)
    assert process_rss_mb() is None


def test_current_process_is_plausible() -> None:
    """This process uses some memory."""
    value = process_rss_mb()
    assert value is None or value > 0
