# =============================================================================
# Docstring
# =============================================================================

"""
Backoff Delay
=============

Exponential backoff delay with a cap and optional jitter.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable
import math
import random

# =============================================================================
# Functions
# =============================================================================


def errors_backoff_delay(
    attempt: int,
    base: float = 1.0,
    factor: float = 2.0,
    max_delay: float | None = 60.0,
    jitter: float = 0.0,
    *,
    rand: Callable[[], float] | None = None,
) -> float:
    """
    Return the wait before the next retry: ``base * factor ** attempt``.

    The delay is capped at ``max_delay`` (``None`` = no cap), then spread
    by ``jitter``: a fraction in ``[0, 1]`` that multiplies the delay by
    a random factor in ``[1 - jitter, 1 + jitter]``. The jittered value is
    capped again, so it never exceeds ``max_delay``. A huge ``attempt``
    does not overflow; it simply reaches the cap.

    Args:
        attempt: Number of retries already made, counted from 0 (the first
            retry waits ``base``). Negative values count as 0.
        base: Delay for attempt 0, in seconds (>= 0).
        factor: Growth per attempt (>= 0; 1 = constant delay).
        max_delay: Upper bound in seconds, or ``None`` for no bound.
        jitter: Random spread as a fraction of the delay, in ``[0, 1]``.
        rand: Source of uniform floats in ``[0, 1)``; tests pass a fixed
            one. ``None`` uses :func:`random.random`.

    Returns:
        The delay in seconds, ``>= 0``.

    Raises:
        ValueError: If a number is negative or not finite (``max_delay``
            may be ``None``), or ``jitter`` is above 1.

    Example:
        >>> errors_backoff_delay(0)
        1.0
        >>> errors_backoff_delay(3)
        8.0
        >>> errors_backoff_delay(10, max_delay=30.0)
        30.0
        >>> errors_backoff_delay(2, base=0.5, factor=3.0, max_delay=None)
        4.5
        >>> errors_backoff_delay(1, jitter=0.5, rand=lambda: 1.0)
        3.0
    """
    for label, number in (("base", base), ("factor", factor)):
        if not math.isfinite(number) or number < 0:
            raise ValueError(
                f"{label} must be finite and >= 0, got {number!r}"
            )
    if max_delay is not None and (math.isnan(max_delay) or max_delay < 0):
        raise ValueError(f"max_delay must be >= 0 or None, got {max_delay!r}")
    if not 0.0 <= jitter <= 1.0:
        raise ValueError(f"jitter must be within [0, 1], got {jitter!r}")

    exponent = max(0, int(attempt))
    try:
        # float() keeps a large int factor from building a huge integer.
        delay = base * float(factor) ** exponent
    except OverflowError:
        delay = math.inf if base else 0.0
    if max_delay is not None:
        delay = min(delay, max_delay)
    if jitter:
        draw = random.random() if rand is None else rand()
        delay *= 1.0 + jitter * (2.0 * draw - 1.0)
        if max_delay is not None:
            delay = min(delay, max_delay)
    if math.isnan(delay):
        # An infinite delay times a zero jitter factor: no wait at all.
        return 0.0
    return max(0.0, delay)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "errors_backoff_delay",
]
