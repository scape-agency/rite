# =============================================================================
# Test: process_limit_memory
# =============================================================================

"""
Tests for rite.system.process.process_limit_memory.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import builtins
import io
import os
import sys
import types

# Import | Libraries
import pytest

# Import | Local Modules
from rite.system.process import process_limit_memory

# =============================================================================
# Helpers
# =============================================================================

INFINITY = -1


def _fake_resource(
    hard: int, calls: list[tuple[int, int]]
) -> types.SimpleNamespace:
    """A stand-in resource module recording setrlimit calls."""
    return types.SimpleNamespace(
        RLIMIT_AS=9,
        RLIM_INFINITY=INFINITY,
        getrlimit=lambda _which: (INFINITY, hard),
        setrlimit=lambda _which, limits: calls.append(limits),
    )


@pytest.fixture
def linux(monkeypatch: pytest.MonkeyPatch) -> pytest.MonkeyPatch:
    """Pretend to be Linux with a 100-page process of 4 KiB pages."""
    monkeypatch.setattr(sys, "platform", "linux")
    # os.sysconf does not exist on Windows: add it there
    monkeypatch.setattr(os, "sysconf", lambda _name: 4096, raising=False)
    real_open = builtins.open

    def fake_open(path: object, *args: object, **kwargs: object) -> object:
        if path == "/proc/self/statm":
            return io.StringIO("100 50 10 1 0 20 0\n")
        return real_open(path, *args, **kwargs)  # type: ignore[call-overload]

    monkeypatch.setattr(builtins, "open", fake_open)
    return monkeypatch


# =============================================================================
# Tests
# =============================================================================


@pytest.mark.parametrize("value", [0, -5, True, 1.5, "64", None])
def test_refuses_non_positive_or_non_int(value: object) -> None:
    """Only a positive int sets a limit."""
    assert process_limit_memory(value) is False  # type: ignore[arg-type]


def test_other_platforms_do_nothing(monkeypatch: pytest.MonkeyPatch) -> None:
    """macOS and Windows return False."""
    monkeypatch.setattr(sys, "platform", "darwin")
    assert process_limit_memory(64) is False


def test_sets_current_plus_extra(linux: pytest.MonkeyPatch) -> None:
    """The soft limit is the current size plus memory_mb."""
    calls: list[tuple[int, int]] = []
    linux.setitem(sys.modules, "resource", _fake_resource(INFINITY, calls))
    assert process_limit_memory(64) is True
    assert calls == [(100 * 4096 + 64 * 1024 * 1024, INFINITY)]


def test_never_above_hard_limit(linux: pytest.MonkeyPatch) -> None:
    """A finite hard limit caps the soft one."""
    calls: list[tuple[int, int]] = []
    linux.setitem(sys.modules, "resource", _fake_resource(1000, calls))
    assert process_limit_memory(64) is True
    assert calls == [(1000, 1000)]


def test_failure_returns_false(linux: pytest.MonkeyPatch) -> None:
    """An OSError from setrlimit is reported as False."""

    def refuse(_which: int, _limits: tuple[int, int]) -> None:
        raise OSError("not permitted")

    fake = _fake_resource(INFINITY, [])
    fake.setrlimit = refuse
    linux.setitem(sys.modules, "resource", fake)
    assert process_limit_memory(64) is False
