# =============================================================================
# Test: decorators_once
# =============================================================================

"""
Tests for rite.functional.decorators.decorators_once.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.functional.decorators.decorators_once import (
    decorators_once,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_decorators_once() -> None:
    """decorators_once should only execute the function once."""

    calls = {"count": 0}

    @decorators_once()
    def get_value() -> int:
        calls["count"] += 1
        return 42

    assert get_value() == 42
    assert get_value() == 42
    assert calls["count"] == 1


def test_decorators_once_thread_safe_and_retries_on_error() -> None:
    """Concurrent first calls run once; a raising call is retried."""
    # Import | Standard Library
    import threading

    calls: list[int] = []
    gate = threading.Barrier(8)

    @decorators_once()
    def setup() -> int:
        calls.append(1)
        return len(calls)

    def worker() -> None:
        gate.wait()
        assert setup() == 1

    threads = [threading.Thread(target=worker) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert calls == [1]

    attempts: list[int] = []

    @decorators_once()
    def fragile() -> str:
        attempts.append(1)
        if len(attempts) == 1:
            raise RuntimeError("boom")
        return "ok"

    try:
        fragile()
    except RuntimeError:
        pass
    assert fragile() == "ok"
    assert fragile() == "ok"
    assert len(attempts) == 2
