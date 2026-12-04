# =============================================================================
# Test: errors_get_chain
# =============================================================================

"""
Tests for rite.diagnostics.errors.errors_get_chain.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.diagnostics.errors.errors_get_chain import (
    errors_get_chain,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_errors_get_chain_single() -> None:
    """Test errors_get_chain with single exception."""
    try:
        raise ValueError("test error")
    except ValueError as e:
        chain = errors_get_chain(e)
        assert len(chain) == 1
        assert isinstance(chain[0], ValueError)


def test_errors_get_chain_with_cause() -> None:
    """Test errors_get_chain with exception cause."""
    try:
        try:
            raise ValueError("root")
        except ValueError as e:
            raise KeyError("wrapped") from e
    except KeyError as e:
        chain = errors_get_chain(e)
        assert len(chain) == 2
        assert isinstance(chain[0], ValueError)
        assert isinstance(chain[1], KeyError)


def test_errors_get_chain_with_context() -> None:
    """Test errors_get_chain with exception context."""
    try:
        try:
            _ = 1 / 0
        except ZeroDivisionError as exc:
            raise ValueError("wrapped") from exc
    except ValueError as e:
        chain = errors_get_chain(e)
        assert len(chain) >= 1
        assert isinstance(chain[-1], ValueError)


def test_errors_get_chain_suppressed_context() -> None:
    """raise ... from None hides the context, as tracebacks do."""
    try:
        try:
            raise ValueError("hidden")
        except ValueError:
            raise KeyError("shown") from None
    except KeyError as exc:
        chain = errors_get_chain(exc)
    assert [type(e) for e in chain] == [KeyError]


def test_errors_get_chain_cycle_terminates() -> None:
    """A hand-built context cycle does not loop forever."""
    first = ValueError("a")
    second = KeyError("b")
    first.__context__ = second
    second.__context__ = first
    chain = errors_get_chain(first)
    assert chain == [second, first]


def test_errors_get_chain_falsy_exception() -> None:
    """An exception whose __bool__ is False is still followed."""

    class Falsy(Exception):
        def __bool__(self) -> bool:
            return False

    outer = Falsy("outer")
    outer.__cause__ = ValueError("root")
    assert [type(e) for e in errors_get_chain(outer)] == [ValueError, Falsy]
