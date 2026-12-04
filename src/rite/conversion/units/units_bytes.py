# =============================================================================
# Docstring
# =============================================================================

"""
Byte Size Unit Conversion
=========================

Format a byte count as a human-readable size such as ``"1.5 MB"``.

Examples
--------
>>> from rite.conversion.units import units_bytes_to_string
>>> units_bytes_to_string(1536)
'1.5 KB'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Sequence
from decimal import Decimal
import math

# =============================================================================
# Constants
# =============================================================================

#: Unit labels for base 1024 (the common ``KB`` spelling) and base 1000.
DEFAULT_LABELS: tuple[str, ...] = ("B", "KB", "MB", "GB", "TB", "PB")

#: IEC unit labels (``iec=True``).
IEC_LABELS: tuple[str, ...] = ("B", "KiB", "MiB", "GiB", "TiB", "PiB")

# =============================================================================
# Functions
# =============================================================================


def units_bytes_to_string(
    value: int | float | Decimal,
    *,
    precision: int = 1,
    bytes_precision: int | None = None,
    base: int = 1024,
    iec: bool = False,
    labels: Sequence[str] | None = None,
) -> str:
    """
    Format a byte count as a human-readable size.

    The unit is the largest one the absolute value reaches; a value that
    rounds up to the next unit is shown in that unit (``1023.96`` KB gives
    ``1.0 MB``, not ``1024.0 KB``). Negative values keep their sign.

    Args:
        value: The size in bytes.
        precision: Decimal places for every unit.
        bytes_precision: Decimal places for the byte unit only (``None``:
            ``precision``; ``0`` gives ``"512 B"``).
        base: ``1024`` (default) or ``1000``.
        iec: Use ``KiB``, ``MiB`` … labels.
        labels: Custom labels, smallest first (overrides ``iec``), e.g.
            ``("bytes", "kB", "MB", "GB", "TB", "PB")``.

    Returns:
        The formatted size, e.g. ``"4.2 MB"``.

    Raises:
        TypeError: If ``value`` is not a number (``bool`` included).
        ValueError: If ``value`` is NaN or infinite, ``base`` is not 1000
            or 1024, or ``labels`` is empty.

    Examples:
        >>> units_bytes_to_string(512)
        '512.0 B'
        >>> units_bytes_to_string(512, bytes_precision=0)
        '512 B'
        >>> units_bytes_to_string(1572864, precision=2)
        '1.50 MB'
        >>> units_bytes_to_string(1536, iec=True)
        '1.5 KiB'
        >>> units_bytes_to_string(-2048)
        '-2.0 KB'

    """
    if isinstance(value, bool) or not isinstance(
        value,
        (int, float, Decimal),
    ):
        raise TypeError(f"a byte count must be a number, got {value!r}")
    number = float(value)
    if math.isnan(number) or math.isinf(number):
        raise ValueError(f"a byte count must be finite, got {value!r}")
    if base not in (1000, 1024):
        raise ValueError(f"base must be 1000 or 1024, got {base!r}")
    units = (
        tuple(labels)
        if labels is not None
        else (IEC_LABELS if iec else DEFAULT_LABELS)
    )
    if not units:
        raise ValueError("labels must not be empty")

    sign = "-" if number < 0 else ""
    size = abs(number)
    index = 0
    while size >= base and index < len(units) - 1:
        size /= base
        index += 1

    places = precision
    if index == 0 and bytes_precision is not None:
        places = bytes_precision
    if round(size, places) >= base and index < len(units) - 1:
        size /= base
        index += 1
        places = precision
    if round(size, places) == 0:
        sign = ""
    return f"{sign}{size:.{places}f} {units[index]}"


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "units_bytes_to_string",
]
