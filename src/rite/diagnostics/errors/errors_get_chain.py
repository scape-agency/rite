# =============================================================================
# Docstring
# =============================================================================

"""
Exception Chain
===============

Get exception chain (cause hierarchy).

Examples
--------
>>> from rite.diagnostics.errors import errors_get_chain
>>> try:
...     try:
...         1 / 0
...     except ZeroDivisionError as e:
...         raise ValueError("Wrapped") from e
... except ValueError as e:
...     chain = errors_get_chain(e)

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def errors_get_chain(exception: BaseException) -> list[BaseException]:
    """
    Get exception chain (cause hierarchy).

    Args:
        exception: Exception to get chain for.

    Follows ``__cause__`` first, then ``__context__`` unless it was
    suppressed with ``raise ... from None``.

    Returns:
        List of exceptions from root cause to final exception.

    Examples:
        >>> try:
        ...     try:
        ...         raise ValueError("root")
        ...     except ValueError as e:
        ...         raise KeyError("wrapped") from e
        ... except KeyError as e:
        ...     chain = errors_get_chain(e)
        ...     len(chain)
        2
    """
    chain: list[BaseException] = []
    seen: set[int] = set()
    current: BaseException | None = exception

    # A hand-built cycle (``a.__context__ = b; b.__context__ = a``) must
    # not loop forever, so stop at the first exception seen twice.
    while current is not None and id(current) not in seen:
        seen.add(id(current))
        chain.append(current)
        if current.__cause__ is not None:
            current = current.__cause__
        elif current.__suppress_context__:
            # ``raise X from None`` hides the context, as tracebacks do.
            current = None
        else:
            current = current.__context__

    return list(reversed(chain))


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["errors_get_chain"]
