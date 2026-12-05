# =============================================================================
# Test: asyncio_keep_alive
# =============================================================================

"""
Tests for rite.functional.asyncio.asyncio_keep_alive.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import asyncio
import importlib

# Import | Libraries
import pytest

# Import | Local Modules
from rite.functional.asyncio.asyncio_keep_alive import asyncio_keep_alive

# =============================================================================
# Test Functions
# =============================================================================


module = importlib.import_module("rite.functional.asyncio.asyncio_keep_alive")


def test_asyncio_keep_alive_holds_until_done() -> None:
    """The task is referenced while running and released when done."""

    async def main() -> int:
        gate = asyncio.Event()

        async def work() -> int:
            await gate.wait()
            return 7

        task = asyncio.create_task(work())
        assert asyncio_keep_alive(task) is task
        assert task in module._TASKS
        gate.set()
        result = await task
        await asyncio.sleep(0)
        assert task not in module._TASKS
        return result

    assert asyncio.run(main()) == 7


def test_asyncio_keep_alive_cancelled() -> None:
    """A cancelled task is released too."""

    async def main() -> None:
        task = asyncio_keep_alive(asyncio.create_task(asyncio.sleep(10)))
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task
        await asyncio.sleep(0)
        assert task not in module._TASKS

    asyncio.run(main())
