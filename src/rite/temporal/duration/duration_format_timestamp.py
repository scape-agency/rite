# =============================================================================
# Docstring
# =============================================================================

"""
Duration Format Timestamp
=========================

Write seconds as a ``hh:mm:ss.mmm`` cue timestamp.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
from fractions import Fraction
import math
from numbers import Real
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def duration_format_timestamp(seconds: Any, *, separator: str = ".") -> str:
    """
    Return ``seconds`` as ``hh:mm:ss.mmm``.

    The cue timestamps of WebVTT (``separator="."``) and SubRip
    (``separator=","``), the inverse of
    :func:`duration_parse_timestamp`; ``separator=""`` leaves the
    milliseconds out (``hh:mm:ss``, rounded to whole seconds). Hours
    have at least two digits; milliseconds are rounded half to even.

    Args:
        seconds: The time in seconds (an ``int``, ``float``,
            ``Decimal`` or ``Fraction``; not a ``bool``).
        separator: ``"."``, ``","`` or ``""``.

    Returns:
        The timestamp.

    Raises:
        TypeError: When ``seconds`` is not a number.
        ValueError: For a negative, NaN or infinite time, or another
            separator.

    Examples:
        >>> duration_format_timestamp(62.5)
        '00:01:02.500'
        >>> duration_format_timestamp(3725.25, separator=",")
        '01:02:05,250'
        >>> duration_format_timestamp(59.6, separator="")
        '00:01:00'
    """
    if separator not in (".", ",", ""):
        raise ValueError(
            f"separator must be '.', ',' or '', not {separator!r}"
        )
    if isinstance(seconds, bool) or not isinstance(seconds, (Real, Decimal)):
        raise TypeError(f"seconds must be a number, not {seconds!r}")
    if isinstance(seconds, Decimal):
        finite = seconds.is_finite()
    elif isinstance(seconds, (int, Fraction)):
        finite = True
    else:
        finite = math.isfinite(seconds)
    if not finite or seconds < 0:
        raise ValueError(f"seconds must be finite and >= 0, not {seconds!r}")
    # Exact arithmetic: 0.0005 * 1000 is not 0.5 in floating point, so a
    # float is read as its shortest decimal text.
    value: int | Decimal | Fraction
    if isinstance(seconds, (int, Decimal, Fraction)):
        value = seconds
    else:
        value = Decimal(repr(float(seconds)))
    millis = round(value * 1000) if separator else round(value) * 1000
    hours, rest = divmod(millis, 3_600_000)
    minutes, rest = divmod(rest, 60_000)
    secs, ms = divmod(rest, 1000)
    text = f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{text}{separator}{ms:03d}" if separator else text


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["duration_format_timestamp"]
