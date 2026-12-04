# =============================================================================
# Test: currying_curry
# =============================================================================

"""
Tests for rite.functional.currying.currying_curry.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.functional.currying.currying_curry import (
    currying_curry,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_currying_curry() -> None:
    """Test that currying_curry transforms function into curried form."""

    def add(a: int, b: int, c: int) -> int:
        return a + b + c

    curried = currying_curry(add)

    assert curried(1)(2)(3) == 6  # type: ignore[operator]

    partial_ab = curried(1, 2)
    assert partial_ab(3) == 6  # type: ignore[operator]

    # Extra arguments are no longer dropped silently
    with pytest.raises(TypeError):
        curried(1, 2, 3, 99)


def test_currying_curry_defaults_and_keywords() -> None:
    """Defaulted parameters are optional; keywords accumulate."""

    def volume(width: int, height: int, depth: int = 1) -> int:
        return width * height * depth

    curried = currying_curry(volume)

    assert curried(2)(3) == 6  # type: ignore[operator]
    assert curried(2, 3, 4) == 24
    assert curried(2)(depth=5)(3) == 30  # type: ignore[operator]
    assert curried(width=2)(height=3) == 6  # type: ignore[operator]
    with pytest.raises(TypeError):
        curried(2, unknown=1)


def test_currying_curry_zero_arity_and_keyword_only() -> None:
    """A function without parameters runs at once; kw-only waits."""

    def constant() -> str:
        return "x"

    def tagged(value: int, *, tag: str) -> str:
        return f"{tag}{value}"

    assert currying_curry(constant)() == "x"
    curried = currying_curry(tagged)
    assert curried(1)(tag="#") == "#1"  # type: ignore[operator]
