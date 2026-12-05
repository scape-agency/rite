# =============================================================================
# Docstring
# =============================================================================

"""
Range Overlap
=============

The length of the overlap of two intervals.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def range_overlap(
    a: tuple[float, float],
    b: tuple[float, float],
) -> float:
    """
    Return how much the intervals ``a`` and ``b`` overlap.

    Each interval is ``(start, end)``; a reversed one is read the
    right way round. Intervals that only touch or do not meet give
    ``0``. For matching time spans (speaker turns against transcript
    segments) or ranges on a line.

    Args:
        a: One interval.
        b: The other interval.

    Returns:
        The length of the intersection (``0`` when there is none).

    Examples:
        >>> range_overlap((0, 10), (5, 20))
        5.0
        >>> range_overlap((0.0, 1.0), (2.0, 3.0))
        0.0
    """
    a_start, a_end = sorted(a)
    b_start, b_end = sorted(b)
    return max(0.0, float(min(a_end, b_end) - max(a_start, b_start)))


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["range_overlap"]
