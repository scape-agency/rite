# =============================================================================
# Test: isobmff_boxes
# =============================================================================

"""
Tests for rite.serialization.isobmff.isobmff_boxes.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import struct

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.isobmff.isobmff_boxes import isobmff_boxes

# =============================================================================
# Helpers
# =============================================================================


def _box(kind: bytes, body: bytes) -> bytes:
    """A box with a 32-bit size."""
    return struct.pack(">I", 8 + len(body)) + kind + body


# =============================================================================
# Test Functions
# =============================================================================


def test_isobmff_boxes_top_level() -> None:
    """Type, start, body and end of each box."""
    data = _box(b"ftyp", b"isom" + b"\x00" * 4) + _box(b"free", b"")
    assert isobmff_boxes(data) == [
        (b"ftyp", 0, 8, 16),
        (b"free", 16, 24, 24),
    ]
    assert isobmff_boxes(bytearray(data)) == isobmff_boxes(memoryview(data))
    assert isobmff_boxes(b"") == []


def test_isobmff_boxes_largesize_and_uuid() -> None:
    """Size 1 reads the 64-bit size; a uuid box has a 16-byte user type."""
    large = struct.pack(">I", 1) + b"mdat" + struct.pack(">Q", 20) + b"abcd"
    user = struct.pack(">I", 8 + 16 + 2) + b"uuid" + b"U" * 16 + b"xy"
    assert isobmff_boxes(large + user) == [
        (b"mdat", 0, 16, 20),
        (b"uuid", 20, 44, 46),
    ]


def test_isobmff_boxes_size_zero_runs_to_end() -> None:
    """A size of 0 runs to the end (of the range)."""
    data = _box(b"ftyp", b"") + struct.pack(">I", 0) + b"mdat" + b"xyz"
    assert isobmff_boxes(data) == [(b"ftyp", 0, 8, 8), (b"mdat", 8, 16, 19)]
    assert isobmff_boxes(data, 8, 17) == [(b"mdat", 8, 16, 17)]


def test_isobmff_boxes_children() -> None:
    """Walk a container again with its body and end."""
    child = _box(b"tkhd", b"12")
    data = _box(b"moov", _box(b"trak", child))
    ((_, _, body, end),) = isobmff_boxes(data)
    ((_, _, inner, inner_end),) = isobmff_boxes(data, body, end)
    assert isobmff_boxes(data, inner, inner_end) == [(b"tkhd", 16, 24, 26)]


@pytest.mark.parametrize(
    ("data", "match"),
    [
        (b"\x00\x00\x00", "header cut short"),
        (struct.pack(">I", 1) + b"mdat" + b"\x00" * 4, "largesize cut short"),
        (struct.pack(">I", 4) + b"free", "smaller than its header"),
        (struct.pack(">I", 1) + b"mdat" + struct.pack(">Q", 8), "smaller"),
        (struct.pack(">I", 12) + b"uuid" + b"U" * 16, "smaller"),
        (struct.pack(">I", 100) + b"mdat" + b"x", "runs past the end"),
    ],
)
def test_isobmff_boxes_broken(data: bytes, match: str) -> None:
    """strict raises; otherwise the walk stops at the broken box."""
    good = _box(b"free", b"")
    with pytest.raises(ValueError, match=match):
        isobmff_boxes(good + data)
    assert isobmff_boxes(good + data, strict=False) == [(b"free", 0, 8, 8)]


@pytest.mark.parametrize(
    ("start", "end"), [(-1, None), (5, 4), (0, 99), (9, None)]
)
def test_isobmff_boxes_refuses_range(start: int, end: int | None) -> None:
    """Offsets outside the data raise ValueError."""
    with pytest.raises(ValueError, match="start <= end"):
        isobmff_boxes(b"\x00" * 8, start, end)


@pytest.mark.parametrize(
    ("data", "start", "end"),
    [("text", 0, None), (b"", True, None), (b"", 0, 1.0)],
)
def test_isobmff_boxes_refuses_types(
    data: object, start: object, end: object
) -> None:
    """Non-bytes data and non-int offsets raise TypeError."""
    with pytest.raises(TypeError):
        isobmff_boxes(data, start, end)  # type: ignore[arg-type]
