# =============================================================================
# Docstring
# =============================================================================

"""
SSE Frame
=========

Write one server-sent event.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.net.sse.sse_lines import sse_lines

# =============================================================================
# Functions
# =============================================================================


def _field(name: str, value: str) -> str:
    """
    Return the ``name: value`` line, refusing a value that is not one line.
    """
    if not isinstance(value, str):
        raise TypeError(f"SSE {name} is a string, not {value!r}")
    if "\r" in value or "\n" in value:
        raise ValueError(f"SSE {name} cannot hold a line break: {value!r}")
    if name == "id" and "\x00" in value:
        raise ValueError("an SSE id cannot hold a NUL character")
    return f"{name}: {value}"


def sse_frame(
    event: str | None,
    data: str | None,
    *,
    id: str | None = None,
    retry: int | None = None,
) -> str:
    """
    Return one event of a ``text/event-stream`` response.

    The ``id``, ``event`` and ``retry`` fields come first, then one
    ``data:`` line per line of ``data`` (split on CRLF, CR and LF
    only, see :func:`sse_lines`), then the blank line that ends the
    event. Serialise structured data first (``json.dumps``) and
    encode the result as UTF-8.

    Args:
        event: The event type, or ``None`` for the default
            (``message``).
        data: The event data, or ``None`` for an event without
            ``data:`` lines (a client does not dispatch it; useful to
            send only ``id`` or ``retry``).
        id: The event id a client sends back as ``Last-Event-ID``.
        retry: The reconnection delay in milliseconds.

    Returns:
        The event text, ending in ``"\\n\\n"``.

    Raises:
        TypeError: For a field of the wrong type (``retry`` must be an
            ``int``, not a ``bool``).
        ValueError: For a line break in ``event`` or ``id``, a NUL in
            ``id``, a negative ``retry``, or no field at all.

    Examples:
        >>> sse_frame("delta", '{"text": "hi"}')
        'event: delta\\ndata: {"text": "hi"}\\n\\n'
        >>> sse_frame(None, "a\\nb", id="7")
        'id: 7\\ndata: a\\ndata: b\\n\\n'
    """
    lines: list[str] = []
    if id is not None:
        lines.append(_field("id", id))
    if event is not None:
        lines.append(_field("event", event))
    if retry is not None:
        if isinstance(retry, bool) or not isinstance(retry, int):
            raise TypeError(f"SSE retry is an int, not {retry!r}")
        if retry < 0:
            raise ValueError(f"SSE retry cannot be negative: {retry}")
        lines.append(f"retry: {retry}")
    if data is not None:
        lines.extend(f"data: {line}" for line in sse_lines(data))
    if not lines:
        raise ValueError("an SSE frame needs at least one field")
    return "\n".join(lines) + "\n\n"


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["sse_frame"]
