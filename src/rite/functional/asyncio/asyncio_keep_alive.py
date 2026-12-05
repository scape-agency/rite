# =============================================================================
# Docstring
# =============================================================================

"""
Asyncio Keep Alive
==================

Hold a strong reference to a fire-and-forget task until it is done.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import asyncio
from typing import Any, TypeVar

# =============================================================================
# Types
# =============================================================================

_Task = TypeVar("_Task", bound="asyncio.Future[Any]")

# =============================================================================
# Constants
# =============================================================================

#: Strong references to the tasks given to :func:`asyncio_keep_alive`.
_TASKS: set[asyncio.Future[Any]] = set()

# =============================================================================
# Functions
# =============================================================================


def asyncio_keep_alive(task: _Task) -> _Task:
    """
    Keep ``task`` referenced until it finishes, and return it.

    The event loop holds only weak references to tasks, so a task
    started with ``asyncio.create_task`` and not stored anywhere can
    be garbage-collected before it is done (the warning in the
    ``asyncio`` documentation). The task is added to a module-level
    set and removed by a done callback.

    Args:
        task: A task or future.

    Returns:
        ``task``, for chaining.

    Examples:
        >>> import asyncio
        >>> async def main():
        ...     task = asyncio_keep_alive(asyncio.create_task(asyncio.sleep(0)))
        ...     await task
        ...     return task.done()
        >>> asyncio.run(main())
        True
    """
    _TASKS.add(task)
    task.add_done_callback(_TASKS.discard)
    return task


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["asyncio_keep_alive"]
