# =============================================================================
# Test: decorators_debounce
# =============================================================================

"""
Tests for rite.functional.decorators.decorators_debounce.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import threading

# Import | Libraries
import pytest

# Import | Local Modules
from rite.functional.decorators.decorators_debounce import (
    decorators_debounce,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_debounce_runs_last_call_once() -> None:
    """A burst of calls runs once, with the last arguments."""
    calls: list[int] = []
    done = threading.Event()

    @decorators_debounce(0.05)
    def record(value: int) -> int:
        calls.append(value)
        done.set()
        return value

    for value in range(5):
        assert record(value) is None
    assert record.pending()  # type: ignore[attr-defined]
    assert done.wait(2.0)
    assert calls == [4]
    assert not record.pending()  # type: ignore[attr-defined]


def test_debounce_flush_and_cancel() -> None:
    """flush runs the pending call now; cancel drops it."""
    calls: list[tuple[int, str]] = []

    @decorators_debounce(60.0)
    def record(value: int, tag: str = "") -> int:
        calls.append((value, tag))
        return value * 2

    assert record.flush() is None  # type: ignore[attr-defined]
    record(1)
    record(2, tag="x")
    assert record.flush() == 4  # type: ignore[attr-defined]
    assert calls == [(2, "x")]
    assert record.flush() is None  # type: ignore[attr-defined]

    record(3)
    record.cancel()  # type: ignore[attr-defined]
    assert not record.pending()  # type: ignore[attr-defined]
    record.cancel()  # type: ignore[attr-defined]
    assert calls == [(2, "x")]


def test_debounce_stale_timer_does_nothing() -> None:
    """A timer replaced by a newer call does not run the function."""
    calls: list[int] = []
    started: list[threading.Timer] = []
    original = threading.Timer

    class CapturingTimer(original):  # type: ignore[misc, valid-type]
        def start(self) -> None:
            started.append(self)  # never really started

    @decorators_debounce(0.0)
    def record(value: int) -> None:
        calls.append(value)

    threading.Timer = CapturingTimer  # type: ignore[misc]
    try:
        record(1)
        record(2)
    finally:
        threading.Timer = original  # type: ignore[misc]
    stale, current = started
    stale.function()  # replaced timer: ignored
    assert calls == []
    current.function()
    assert calls == [2]
    current.function()  # already ran: nothing pending
    assert calls == [2]


def test_debounce_keeps_metadata() -> None:
    """wraps keeps the name and docstring."""

    @decorators_debounce(0.1)
    def named() -> None:
        """Doc."""

    assert named.__name__ == "named"
    assert named.__doc__ == "Doc."


@pytest.mark.parametrize("wait", [-1.0, float("nan")])
def test_debounce_rejects_bad_wait(wait: float) -> None:
    """Negative or NaN wait times raise ValueError."""
    with pytest.raises(ValueError):
        decorators_debounce(wait)
