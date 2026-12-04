# =============================================================================
# Docstring
# =============================================================================

"""
Retry Decorator
===============

Retry a sync or async function with capped exponential backoff.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import asyncio
from collections.abc import Callable
from dataclasses import dataclass
import functools
import inspect
import logging
import time
from typing import Any, cast, TypeVar

# Import | Local Modules
from .errors_backoff_delay import errors_backoff_delay

# =============================================================================
# Types
# =============================================================================

F = TypeVar("F", bound=Callable[..., Any])

# =============================================================================
# Functions
# =============================================================================


def errors_retry(
    max_attempts: int = 3,
    delay: float = 1.0,
    backoff: float = 2.0,
    max_delay: float | None = 60.0,
    jitter: bool | float = True,
    exceptions: type[BaseException] | tuple[type[BaseException], ...] = (
        Exception,
    ),
    on_retry: Callable[[BaseException, int], None] | None = None,
    logger: logging.Logger | None = None,
) -> Callable[[F], F]:
    """
    Decorator that retries a function when it raises.

    The wait before retry ``n`` (counted from 1) is
    ``delay * backoff ** (n - 1)``, capped at ``max_delay`` and spread by
    ``jitter`` (see :func:`errors_backoff_delay`). Coroutine functions get
    an async wrapper that waits with :func:`asyncio.sleep`. After the last
    attempt the original exception is re-raised unchanged.

    Args:
        max_attempts: Total attempts, including the first call (>= 1).
        delay: Wait before the first retry, in seconds (>= 0).
        backoff: Multiplier for the wait after each retry (>= 0).
        max_delay: Longest single wait in seconds; ``None`` for no cap.
        jitter: ``True`` multiplies each wait by a random factor in
            ``[0.5, 1.5]`` (the same as ``0.5``); a float in ``[0, 1]``
            sets that spread; ``False`` or ``0`` waits exactly.
        exceptions: Exception type, or tuple of types, that trigger a
            retry; anything else propagates at once.
        on_retry: Called as ``on_retry(exception, attempt)`` before each
            wait, with the attempt that just failed (counted from 1).
        logger: When given, each retry is logged at WARNING and the final
            failure at ERROR. Silent by default.

    Returns:
        A decorator that keeps the function's signature and metadata.

    Raises:
        ValueError: If ``max_attempts`` is below 1 or a delay setting is
            negative or not finite.
        TypeError: If ``max_attempts`` is not an int.

    Example:
        >>> calls = []
        >>> @errors_retry(max_attempts=3, delay=0)
        ... def flaky():
        ...     calls.append(1)
        ...     if len(calls) < 3:
        ...         raise ConnectionError("try again")
        ...     return "ok"
        >>> flaky()
        'ok'
        >>> len(calls)
        3
    """
    if isinstance(max_attempts, bool) or not isinstance(max_attempts, int):
        raise TypeError(f"max_attempts must be an int, got {max_attempts!r}")
    if max_attempts < 1:
        raise ValueError(f"max_attempts must be >= 1, got {max_attempts}")
    policy = _RetryPolicy(
        max_attempts=max_attempts,
        delay=delay,
        backoff=backoff,
        max_delay=max_delay,
        jitter=0.5 if jitter is True else float(jitter),
        on_retry=on_retry,
        logger=logger,
    )
    # Validate every number once, up front, instead of on the first retry.
    policy.wait_for(1)

    def decorator(func: F) -> F:
        return _retry_wrap(func, exceptions, policy)

    return decorator


# =============================================================================
# Helpers
# =============================================================================


@dataclass(frozen=True)
class _RetryPolicy:
    """Settings of one ``errors_retry`` decorator."""

    max_attempts: int
    delay: float
    backoff: float
    max_delay: float | None
    jitter: float
    on_retry: Callable[[BaseException, int], None] | None
    logger: logging.Logger | None

    def wait_for(self, attempt: int) -> float:
        """Wait after failed attempt ``attempt`` (counted from 1)."""
        return errors_backoff_delay(
            attempt - 1, self.delay, self.backoff, self.max_delay, self.jitter
        )

    def after_failure(
        self, name: str, exc: BaseException, attempt: int
    ) -> float | None:
        """Log and call the hook; None means give up, else the wait."""
        if attempt >= self.max_attempts:
            if self.logger is not None:
                self.logger.error(
                    "%s failed after %d attempts: %s", name, attempt, exc
                )
            return None
        wait = self.wait_for(attempt)
        if self.logger is not None:
            self.logger.warning(
                "%s attempt %d/%d failed: %s. Retrying in %.2fs",
                name,
                attempt,
                self.max_attempts,
                exc,
                wait,
            )
        if self.on_retry is not None:
            self.on_retry(exc, attempt)
        return wait


def _retry_wrap(
    func: F,
    exceptions: type[BaseException] | tuple[type[BaseException], ...],
    policy: _RetryPolicy,
) -> F:
    """Wrap ``func`` (sync or coroutine function) with ``policy``."""
    name = getattr(func, "__qualname__", repr(func))

    if inspect.iscoroutinefunction(func):

        @functools.wraps(func)
        async def async_wrapper(*args: Any, **kwargs: Any) -> Any:
            attempt = 0
            while True:
                attempt += 1
                try:
                    return await func(*args, **kwargs)
                except exceptions as exc:
                    wait = policy.after_failure(name, exc, attempt)
                    if wait is None:
                        raise
                    await asyncio.sleep(wait)

        return cast(F, async_wrapper)

    @functools.wraps(func)
    def sync_wrapper(*args: Any, **kwargs: Any) -> Any:
        attempt = 0
        while True:
            attempt += 1
            try:
                return func(*args, **kwargs)
            except exceptions as exc:
                wait = policy.after_failure(name, exc, attempt)
                if wait is None:
                    raise
                time.sleep(wait)

    return cast(F, sync_wrapper)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "errors_retry",
]
