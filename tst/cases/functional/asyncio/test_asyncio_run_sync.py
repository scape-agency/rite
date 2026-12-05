# =============================================================================
# Test: asyncio_run_sync
# =============================================================================

"""
Tests for rite.functional.asyncio.asyncio_run_sync.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import asyncio
from contextvars import ContextVar
import threading

# Import | Libraries
import pytest

# Import | Local Modules
from rite.functional.asyncio.asyncio_run_sync import asyncio_run_sync

# =============================================================================
# Test Functions
# =============================================================================


REQUEST: ContextVar[str] = ContextVar("REQUEST", default="none")


async def _double(value: int) -> int:
    await asyncio.sleep(0)
    return value * 2


async def _request() -> str:
    return REQUEST.get()


async def _fail() -> None:
    raise LookupError("nothing here")


def test_asyncio_run_sync_without_loop() -> None:
    """Outside a loop the awaitable runs on a new one."""
    assert asyncio_run_sync(_double(21)) == 42


def test_asyncio_run_sync_inside_loop() -> None:
    """Inside a running loop it runs in a worker, context copied."""

    async def main() -> tuple[int, str, bool]:
        REQUEST.set("req-1")
        caller = threading.get_ident()

        async def thread() -> int:
            return threading.get_ident()

        return (
            asyncio_run_sync(_double(5)),
            asyncio_run_sync(_request()),
            asyncio_run_sync(thread()) != caller,
        )

    assert asyncio.run(main()) == (10, "req-1", True)


def test_asyncio_run_sync_not_awaitable() -> None:
    """Values that are not awaitable come back unchanged."""
    item = object()
    assert asyncio_run_sync(item) is item  # type: ignore[arg-type]


def test_asyncio_run_sync_propagates() -> None:
    """An exception in the awaitable reaches the caller."""
    with pytest.raises(LookupError, match="nothing here"):
        asyncio_run_sync(_fail())

    async def main() -> None:
        asyncio_run_sync(_fail())

    with pytest.raises(LookupError, match="nothing here"):
        asyncio.run(main())
