# =============================================================================
# Test: memoization_memoize
# =============================================================================

"""
Tests for rite.functional.memoization.memoization_memoize.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.functional.memoization.memoization_memoize import (
    memoization_memoize,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_memoization_memoize() -> None:
    """memoization_memoize should cache results based on arguments."""

    calls: dict[str, int] = {"count": 0}

    @memoization_memoize()
    def inc(x: int) -> int:
        calls["count"] += 1
        return x + 1

    assert inc(1) == 2
    assert inc(1) == 2
    assert calls["count"] == 1

    assert inc(2) == 3
    assert calls["count"] == 2


def test_memoize_unhashable_arguments() -> None:
    """Lists and dicts are keyed by their JSON form instead of raising."""
    calls: list[object] = []

    @memoization_memoize()
    def total(values: list[int], options: dict[str, int] | None = None) -> int:
        calls.append(values)
        return sum(values) + sum((options or {}).values())

    assert total([1, 2]) == 3
    assert total([1, 2]) == 3
    assert total([1, 2], options={"b": 1, "a": 2}) == 6
    assert total([1, 2], options={"a": 2, "b": 1}) == 6
    assert len(calls) == 2


def test_memoize_unserialisable_falls_back_to_repr() -> None:
    """Values JSON cannot key (mixed-type dict keys, cycles) use repr."""
    calls: list[object] = []

    @memoization_memoize()
    def echo(value: object) -> object:
        calls.append(value)
        return value

    mixed = {1: "a", "b": 2}
    assert echo(mixed) is mixed
    assert echo({1: "a", "b": 2}) is mixed
    cyclic: list[object] = []
    cyclic.append(cyclic)
    assert echo(cyclic) is cyclic
    assert len(calls) == 2


def test_memoize_maxsize_evicts_least_recent() -> None:
    """maxsize keeps the most recently used results."""
    calls: list[int] = []

    @memoization_memoize(maxsize=2)
    def square(x: int) -> int:
        calls.append(x)
        return x * x

    square(1)
    square(2)
    square(1)  # 1 is now most recent
    square(3)  # evicts 2
    assert list(square.cache.values()) == [1, 9]  # type: ignore[attr-defined]
    square(2)
    assert calls == [1, 2, 3, 2]
    square.cache_clear()  # type: ignore[attr-defined]
    assert len(square.cache) == 0  # type: ignore[attr-defined]


def test_memoize_does_not_cache_exceptions_and_none() -> None:
    """Exceptions propagate uncached; a None result is cached."""
    calls: list[int] = []

    @memoization_memoize()
    def flaky(x: int) -> None:
        calls.append(x)
        if len(calls) == 1:
            raise RuntimeError("first call fails")

    with pytest.raises(RuntimeError):
        flaky(1)
    assert flaky(1) is None
    assert flaky(1) is None
    assert calls == [1, 1]


def test_memoize_rejects_bad_maxsize() -> None:
    """maxsize below 1 raises ValueError."""
    with pytest.raises(ValueError):
        memoization_memoize(maxsize=0)
