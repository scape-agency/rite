# =============================================================================
# Docstring
# =============================================================================

"""
ISO BMFF Boxes
==============

Walk the boxes of an ISO base media file (MP4, MOV, HEIF, AVIF, JPEG
XL containers).

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def isobmff_boxes(
    data: bytes | bytearray | memoryview,
    start: int = 0,
    end: int | None = None,
    *,
    strict: bool = True,
) -> list[tuple[bytes, int, int, int]]:
    """
    Return the boxes between ``start`` and ``end`` of ``data``.

    Each box is ``(type, start, body, end)``: its four-byte type, the
    offset of its header, of its body (after the 32-bit size and
    type, the 64-bit ``largesize`` when the size is 1, and the
    16-byte user type of a ``uuid`` box) and the offset just past
    it. A size of 0 runs to ``end`` (ISO/IEC 14496-12, 4.2), so that
    box is the last. Only one level is read: walk a container box
    again with its ``body`` and ``end``.

    Args:
        data: The file, or the part of it that holds the boxes.
        start: Where the first box starts.
        end: Where the boxes end (``None``: the end of ``data``).
        strict: Raise for a broken box (its header or body cut short,
            or a size smaller than its header); without it the walk
            stops there and returns the boxes before it.

    Returns:
        The boxes in file order.

    Raises:
        TypeError: When ``data`` is not bytes-like or an offset is
            not an ``int``.
        ValueError: When ``0 <= start <= end <= len(data)`` does not
            hold, or (``strict``) for a broken box.

    Examples:
        >>> isobmff_boxes(b"\\x00\\x00\\x00\\x08free\\x00\\x00\\x00\\x0aftyp..")
        [(b'free', 0, 8, 8), (b'ftyp', 8, 16, 18)]
    """
    view = memoryview(data).cast("B")
    limit = len(view) if end is None else end
    for offset in (start, limit):
        if isinstance(offset, bool) or not isinstance(offset, int):
            raise TypeError(f"an offset is an int, not {offset!r}")
    if not 0 <= start <= limit <= len(view):
        raise ValueError(
            f"need 0 <= start <= end <= {len(view)}, not {start} and {limit}"
        )
    boxes: list[tuple[bytes, int, int, int]] = []
    pos = start
    while pos < limit:
        problem = ""
        header = 8
        size = 0
        kind = b""
        if pos + 8 > limit:
            problem = "box header cut short"
        else:
            size = int.from_bytes(view[pos : pos + 4], "big")
            kind = bytes(view[pos + 4 : pos + 8])
            if size == 1:
                header = 16
                if pos + 16 > limit:
                    problem = "box largesize cut short"
                else:
                    size = int.from_bytes(view[pos + 8 : pos + 16], "big")
            elif size == 0:
                size = limit - pos
            if kind == b"uuid":
                header += 16
            if not problem and size < header:
                problem = f"box size {size} is smaller than its header"
            elif not problem and pos + size > limit:
                problem = f"box {kind!r} at {pos} runs past the end"
        if problem:
            if strict:
                raise ValueError(f"{problem} (offset {pos})")
            break
        boxes.append((kind, pos, pos + header, pos + size))
        pos += size
    return boxes


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["isobmff_boxes"]
