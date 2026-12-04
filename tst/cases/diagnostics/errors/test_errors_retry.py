# =============================================================================
# Test: errors_retry
# =============================================================================

"""
Tests for rite.diagnostics.errors.errors_retry.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.diagnostics.errors.errors_retry import (
    errors_retry,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_errors_retry() -> None:
    """Test errors_retry() decorator."""
    # Import | Standard Library
    import time

    # Test successful call without retry
    call_count = 0

    @errors_retry(max_attempts=3, delay=0.01)
    def success() -> str:
        nonlocal call_count
        call_count += 1
        return "success"

    result = success()
    assert result == "success"
    assert call_count == 1

    # Test retry on failure then success
    attempt_count = 0

    @errors_retry(max_attempts=3, delay=0.01)
    def flaky() -> str:
        nonlocal attempt_count
        attempt_count += 1
        if attempt_count < 3:
            raise ValueError("fail")
        return "success"

    result = flaky()
    assert result == "success"
    assert attempt_count == 3

    # Test max attempts exceeded
    @errors_retry(max_attempts=2, delay=0.01)
    def always_fails() -> None:
        raise RuntimeError("always fails")

    with pytest.raises(RuntimeError):
        always_fails()

    # Test specific exception catching
    @errors_retry(max_attempts=3, delay=0.01, exceptions=(ValueError,))
    def fails_with_type_error() -> None:
        raise TypeError("not caught")

    with pytest.raises(TypeError):
        fails_with_type_error()

    # Test backoff multiplier
    timings = []

    @errors_retry(max_attempts=3, delay=0.01, backoff=2.0)
    def track_delays() -> None:
        timings.append(time.time())
        if len(timings) < 3:
            raise ValueError("fail")

    track_delays()
    assert len(timings) == 3

    # Test catching multiple exceptions
    @errors_retry(
        max_attempts=2, delay=0.01, exceptions=(ValueError, KeyError)
    )
    def multi_exception() -> str:
        raise KeyError("test")

    with pytest.raises(KeyError):
        multi_exception()

    # Test with no exceptions (default)
    @errors_retry(max_attempts=2, delay=0.01)
    def default_exception() -> None:
        raise RuntimeError("caught")

    with pytest.raises(RuntimeError):
        default_exception()


# =============================================================================
# Validation, waits, hooks, logging and async
# =============================================================================


@pytest.fixture
def sleeps(monkeypatch: pytest.MonkeyPatch) -> list[float]:
    """Record time.sleep and asyncio.sleep calls instead of waiting."""
    # Import | Standard Library
    import asyncio
    import time

    recorded: list[float] = []

    async def fake_async_sleep(seconds: float) -> None:
        recorded.append(seconds)

    monkeypatch.setattr(time, "sleep", recorded.append)
    monkeypatch.setattr(asyncio, "sleep", fake_async_sleep)
    return recorded


@pytest.mark.parametrize("attempts", [0, -1])
def test_rejects_attempts_below_one(attempts: int) -> None:
    """max_attempts < 1 is refused at decoration time."""
    with pytest.raises(ValueError, match="max_attempts"):
        errors_retry(max_attempts=attempts)


@pytest.mark.parametrize("attempts", [True, 2.0, "3", None])
def test_rejects_non_int_attempts(attempts: object) -> None:
    """max_attempts must be a real int."""
    with pytest.raises(TypeError):
        errors_retry(max_attempts=attempts)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "kwargs",
    [
        {"delay": -1.0},
        {"delay": float("nan")},
        {"backoff": float("inf")},
        {"max_delay": -1.0},
        {"jitter": 1.5},
        {"jitter": -0.1},
        {"jitter": float("nan")},
    ],
)
def test_rejects_bad_delay_settings(kwargs: dict[str, float]) -> None:
    """Delay settings are validated up front."""
    with pytest.raises(ValueError):
        errors_retry(**kwargs)  # type: ignore[arg-type]


def test_waits_grow_and_are_capped(sleeps: list[float]) -> None:
    """Waits follow delay * backoff ** n, capped at max_delay."""

    @errors_retry(
        max_attempts=5, delay=1.0, backoff=3.0, max_delay=5.0, jitter=0
    )
    def always() -> None:
        raise OSError("down")

    with pytest.raises(OSError, match="down"):
        always()
    assert sleeps == [1.0, 3.0, 5.0, 5.0]


def test_jitter_true_is_half_spread(
    sleeps: list[float], monkeypatch: pytest.MonkeyPatch
) -> None:
    """jitter=True multiplies the wait by a factor in [0.5, 1.5]."""
    # Import | Standard Library
    import random

    monkeypatch.setattr(random, "random", lambda: 0.0)

    @errors_retry(max_attempts=2, delay=2.0)
    def fail_once() -> None:
        raise OSError

    with pytest.raises(OSError):
        fail_once()
    assert sleeps == [1.0]


def test_single_attempt_never_sleeps(sleeps: list[float]) -> None:
    """max_attempts=1 calls once and re-raises the original error."""
    error = KeyError("k")

    @errors_retry(max_attempts=1)
    def once() -> None:
        raise error

    with pytest.raises(KeyError) as info:
        once()
    assert info.value is error
    assert sleeps == []


def test_on_retry_hook_and_logger(
    sleeps: list[float], caplog: pytest.LogCaptureFixture
) -> None:
    """on_retry gets (exception, attempt); the logger gets the story."""
    # Import | Standard Library
    import logging

    seen: list[tuple[str, int]] = []
    logger = logging.getLogger("rite.test.retry")

    @errors_retry(
        max_attempts=3,
        delay=0,
        jitter=False,
        on_retry=lambda exc, n: seen.append((str(exc), n)),
        logger=logger,
    )
    def always() -> None:
        raise RuntimeError("nope")

    with caplog.at_level(logging.WARNING, logger="rite.test.retry"):
        with pytest.raises(RuntimeError):
            always()
    assert seen == [("nope", 1), ("nope", 2)]
    levels = [record.levelname for record in caplog.records]
    assert levels == ["WARNING", "WARNING", "ERROR"]
    assert "always" in caplog.records[-1].getMessage()


def test_keeps_metadata() -> None:
    """functools.wraps keeps the name and docstring."""

    @errors_retry()
    def documented() -> int:
        """Doc."""
        return 1

    assert documented.__name__ == "documented"
    assert documented.__doc__ == "Doc."
    assert documented() == 1


def test_async_function_retries(sleeps: list[float]) -> None:
    """Coroutine functions are awaited and retried with asyncio.sleep."""
    # Import | Standard Library
    import asyncio
    import inspect

    calls: list[int] = []

    @errors_retry(max_attempts=3, delay=0.5, jitter=False)
    async def flaky() -> str:
        calls.append(1)
        if len(calls) < 3:
            raise ConnectionError("later")
        return "done"

    assert inspect.iscoroutinefunction(flaky)
    assert asyncio.run(flaky()) == "done"
    assert sleeps == [0.5, 1.0]


def test_async_function_gives_up(sleeps: list[float]) -> None:
    """The async wrapper re-raises after the last attempt."""
    # Import | Standard Library
    import asyncio

    @errors_retry(max_attempts=2, delay=0, jitter=False)
    async def broken() -> None:
        raise ValueError("bad")

    with pytest.raises(ValueError, match="bad"):
        asyncio.run(broken())
    assert sleeps == [0.0]


def test_async_unlisted_exception_propagates(sleeps: list[float]) -> None:
    """An exception outside `exceptions` is not retried (async)."""
    # Import | Standard Library
    import asyncio

    @errors_retry(exceptions=(OSError,))
    async def wrong() -> None:
        raise TypeError("t")

    with pytest.raises(TypeError):
        asyncio.run(wrong())
    assert sleeps == []


def test_single_exception_type_accepted(sleeps: list[float]) -> None:
    """exceptions may be one class instead of a tuple."""
    calls: list[int] = []

    @errors_retry(max_attempts=2, delay=0, exceptions=KeyError)
    def flaky() -> int:
        calls.append(1)
        if len(calls) == 1:
            raise KeyError("first")
        return len(calls)

    assert flaky() == 2
