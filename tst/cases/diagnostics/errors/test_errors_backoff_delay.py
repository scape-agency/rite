# =============================================================================
# Test: errors_backoff_delay
# =============================================================================

"""
Tests for rite.diagnostics.errors.errors_backoff_delay.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import math

# Import | Libraries
import pytest

# Import | Local Modules
from rite.diagnostics.errors import errors_backoff_delay

# =============================================================================
# Tests
# =============================================================================


@pytest.mark.parametrize(
    ("attempt", "expected"),
    [(0, 1.0), (1, 2.0), (2, 4.0), (5, 32.0), (9, 60.0)],
)
def test_exponential_with_default_cap(attempt: int, expected: float) -> None:
    """base * factor ** attempt, capped at 60 by default."""
    assert errors_backoff_delay(attempt) == expected


def test_negative_attempt_counts_as_zero() -> None:
    """Negative attempts give the base delay."""
    assert errors_backoff_delay(-3, base=0.25) == 0.25


def test_no_cap_and_huge_attempt() -> None:
    """A huge attempt hits the cap without OverflowError, or inf uncapped."""
    assert errors_backoff_delay(10**6, max_delay=30.0) == 30.0
    assert errors_backoff_delay(10**6, max_delay=None) == math.inf
    assert errors_backoff_delay(10**6, base=0.0, max_delay=None) == 0.0
    # An int factor must not build a giant integer.
    assert errors_backoff_delay(10**7, factor=2, max_delay=5.0) == 5.0


def test_constant_and_shrinking_factor() -> None:
    """factor 1 keeps the delay; factor 0 drops it after the first."""
    assert errors_backoff_delay(7, base=3.0, factor=1.0) == 3.0
    assert errors_backoff_delay(1, base=3.0, factor=0.0) == 0.0


def test_jitter_bounds_and_cap() -> None:
    """Jitter spreads within [1-j, 1+j] and never passes the cap."""
    assert errors_backoff_delay(1, jitter=0.25, rand=lambda: 0.0) == 1.5
    assert errors_backoff_delay(1, jitter=0.25, rand=lambda: 0.5) == 2.0
    assert errors_backoff_delay(9, jitter=0.5, rand=lambda: 0.99) == 60.0
    assert errors_backoff_delay(1, jitter=1.0, rand=lambda: 0.0) == 0.0
    assert (
        errors_backoff_delay(
            10**6, max_delay=None, jitter=1.0, rand=lambda: 0.0
        )
        == 0.0
    )
    for _ in range(200):
        assert 1.0 <= errors_backoff_delay(1, jitter=0.5) <= 3.0


@pytest.mark.parametrize(
    "kwargs",
    [
        {"base": -1.0},
        {"base": math.nan},
        {"base": math.inf},
        {"factor": -2.0},
        {"factor": math.nan},
        {"max_delay": -0.1},
        {"max_delay": math.nan},
        {"jitter": -0.01},
        {"jitter": 1.01},
        {"jitter": math.nan},
    ],
)
def test_rejects_bad_numbers(kwargs: dict[str, float]) -> None:
    """Negative, NaN and infinite settings raise ValueError."""
    with pytest.raises(ValueError):
        errors_backoff_delay(1, **kwargs)  # type: ignore[arg-type]


def test_infinite_cap_is_allowed() -> None:
    """max_delay may be infinity (same as None)."""
    assert errors_backoff_delay(3, max_delay=math.inf) == 8.0
