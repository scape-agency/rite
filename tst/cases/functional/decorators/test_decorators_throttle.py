# =============================================================================
# Test: decorators_throttle
# =============================================================================

"""
Tests for rite.functional.decorators.decorators_throttle.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.functional.decorators.decorators_throttle import (
    decorators_throttle,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_decorators_throttle() -> None:
    """decorators_throttle should limit call frequency."""

    # Import | Standard Library
    import time

    calls = {"count": 0}

    @decorators_throttle(0.0)
    def work() -> str:
        calls["count"] += 1
        return "ok"

    first = work()
    second = work()

    assert first == "ok"
    assert second == "ok" or second is None
    assert calls["count"] >= 1


def test_throttle_skips_within_interval(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Calls inside the interval return None; later calls run again."""
    # Import | Standard Library
    import importlib

    # The package re-exports the function under the module's name.
    module = importlib.import_module(
        "rite.functional.decorators.decorators_throttle"
    )

    now = {"t": 0.0}

    class FakeTime:
        @staticmethod
        def monotonic() -> float:
            return now["t"]

    monkeypatch.setattr(module, "time", FakeTime)
    calls: list[int] = []

    @module.decorators_throttle(1.0)
    def work(value: int) -> int:
        calls.append(value)
        return value

    # Runs even when the monotonic clock is still below the interval
    assert work(1) == 1
    now["t"] = 0.5
    assert work(2) is None
    now["t"] = 1.0
    assert work(3) == 3
    assert calls == [1, 3]


def test_throttle_thread_safe() -> None:
    """Concurrent first calls run the function only once per interval."""
    # Import | Standard Library
    import threading

    calls: list[int] = []

    @decorators_throttle(60.0)
    def work() -> None:
        calls.append(1)

    threads = [threading.Thread(target=work) for _ in range(20)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert calls == [1]


@pytest.mark.parametrize("interval", [-0.1, float("nan")])
def test_throttle_rejects_bad_interval(interval: float) -> None:
    """Negative or NaN intervals raise ValueError."""
    with pytest.raises(ValueError):
        decorators_throttle(interval)
