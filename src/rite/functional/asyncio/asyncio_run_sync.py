# =============================================================================
# Docstring
# =============================================================================

"""
Asyncio Run Sync
================

Run an awaitable to completion from synchronous code.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import asyncio
from collections.abc import Awaitable
from concurrent.futures import ThreadPoolExecutor
import contextvars
import inspect
from typing import cast, TypeVar

# =============================================================================
# Types
# =============================================================================

_T = TypeVar("_T")

# =============================================================================
# Functions
# =============================================================================


def asyncio_run_sync(awaitable: Awaitable[_T]) -> _T:
    """
    Run ``awaitable`` and return its result, from synchronous code.

    Without a running event loop in this thread it runs on a new one
    (``asyncio.run``). Inside a running loop, where ``asyncio.run``
    is not allowed (a sync handler called from async code), it runs
    on a new loop in a short-lived worker thread, in a copy of the
    caller's ``contextvars`` context (request-scoped values stay
    visible), and this thread blocks until it is done. So the
    awaitable must not need the caller's loop (a ``Future`` or task
    of that loop would deadlock). A value that is not awaitable is
    returned as it is, so a handler may be sync or ``async def``.
    Exceptions propagate.

    Args:
        awaitable: A coroutine or other awaitable.

    Returns:
        The awaitable's result.

    Examples:
        >>> async def answer():
        ...     return 42
        >>> asyncio_run_sync(answer())
        42
        >>> asyncio_run_sync("not awaitable")
        'not awaitable'
    """
    candidate: object = awaitable
    if not inspect.isawaitable(candidate):
        return cast(_T, candidate)

    async def _await() -> _T:
        """Await the awaitable inside a coroutine for asyncio.run."""
        return await awaitable

    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(_await())
    context = contextvars.copy_context()
    with ThreadPoolExecutor(max_workers=1) as pool:
        return pool.submit(context.run, asyncio.run, _await()).result()


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["asyncio_run_sync"]
