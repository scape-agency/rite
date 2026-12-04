# =============================================================================
# Test: metrics_counter
# =============================================================================

"""
Tests for rite.diagnostics.metrics.metrics_counter.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.diagnostics.metrics.metrics_counter import (
    metrics_counter,
)

# =============================================================================
# Test Class: metrics_counter
# =============================================================================


class Testmetrics_counter:
    """Tests for metrics_counter class."""

    def test_instantiation(self) -> None:
        """Test metrics_counter can be instantiated."""
        instance = metrics_counter("test_counter")
        assert instance is not None
        assert instance.name == "test_counter"
        assert instance.value == 0.0

    def test_value(self) -> None:
        """Test metrics_counter.value property."""
        instance = metrics_counter("test_counter")
        assert instance.value == 0.0
        instance.increment()
        assert instance.value == 1.0

    def test_increment(self) -> None:
        """Test metrics_counter.increment() method."""
        instance = metrics_counter("test_counter")
        instance.increment()
        assert instance.value == 1.0
        instance.increment(5)
        assert instance.value == 6.0

    def test_reset(self) -> None:
        """Test metrics_counter.reset() method."""
        instance = metrics_counter("test_counter")
        instance.increment(10)
        instance.reset()
        assert instance.value == 0.0

    def test_increment_negative_raises(self) -> None:
        """Test metrics_counter.increment() with negative amount raises error."""
        instance = metrics_counter("test_counter")
        with pytest.raises(ValueError, match="can only increase"):
            instance.increment(-5)


@pytest.mark.parametrize("amount", [-1.0, float("nan"), float("inf")])
def test_counter_rejects_bad_amounts(amount: float) -> None:
    """Negative, NaN and infinite increments raise."""
    counter = metrics_counter("c")
    with pytest.raises(ValueError):
        counter.increment(amount)
    assert counter.value == 0.0


def test_counter_thread_safe() -> None:
    """Concurrent increments are not lost."""
    # Import | Standard Library
    import threading

    counter = metrics_counter("c")

    def work() -> None:
        for _ in range(2000):
            counter.increment()

    threads = [threading.Thread(target=work) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert counter.value == 16000.0
