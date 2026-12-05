# =============================================================================
# Test: process_malloc_trim
# =============================================================================

"""
Tests for rite.system.process.process_malloc_trim.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import ctypes
import importlib
import sys
from types import SimpleNamespace

# Import | Libraries
import pytest

# Import | Local Modules
from rite.system.process.process_malloc_trim import process_malloc_trim

# =============================================================================
# Test Functions
# =============================================================================


module = importlib.import_module("rite.system.process.process_malloc_trim")


class _Trim:
    """A stand-in for the ctypes function."""

    def __init__(self, error: Exception | None = None) -> None:
        self.calls: list[int] = []
        self.error = error

    def __call__(self, pad: int) -> int:
        self.calls.append(pad)
        if self.error is not None:
            raise self.error
        return 1


@pytest.fixture(autouse=True)
def fresh(monkeypatch: pytest.MonkeyPatch) -> None:
    """Forget the looked-up function before and after each test."""
    monkeypatch.setattr(module, "_TRIM", {})


def _linux(monkeypatch: pytest.MonkeyPatch, libc: object) -> list[object]:
    opened: list[object] = []

    def _cdll(name: object) -> object:
        opened.append(name)
        if isinstance(libc, Exception):
            raise libc
        return libc

    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setattr(ctypes, "CDLL", _cdll)
    return opened


def test_process_malloc_trim_not_linux(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Off Linux there is nothing to call."""
    monkeypatch.setattr(sys, "platform", "darwin")
    assert process_malloc_trim() is False


def test_process_malloc_trim_calls_once_looked_up(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """malloc_trim(0) runs; the lookup happens once."""
    trim = _Trim()
    opened = _linux(monkeypatch, SimpleNamespace(malloc_trim=trim))
    assert process_malloc_trim() is True
    assert process_malloc_trim() is True
    assert trim.calls == [0, 0]
    assert len(opened) == 1
    assert trim.argtypes == [ctypes.c_size_t]  # type: ignore[attr-defined]


@pytest.mark.parametrize(
    "libc", [OSError("no libc"), SimpleNamespace()], ids=["oserror", "musl"]
)
def test_process_malloc_trim_unavailable(
    monkeypatch: pytest.MonkeyPatch, libc: object
) -> None:
    """No libc or no malloc_trim in it gives False."""
    _linux(monkeypatch, libc)
    assert process_malloc_trim() is False


def test_process_malloc_trim_failure(monkeypatch: pytest.MonkeyPatch) -> None:
    """A failing call gives False instead of raising."""
    _linux(monkeypatch, SimpleNamespace(malloc_trim=_Trim(OSError("x"))))
    assert process_malloc_trim() is False
