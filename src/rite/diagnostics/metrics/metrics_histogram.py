# =============================================================================
# Docstring
# =============================================================================

"""
Histogram Metric
================

Histogram to track distribution of values.

Examples
--------
>>> from rite.diagnostics.metrics import metrics_histogram
>>> hist = metrics_histogram("response_time")
>>> hist.observe(0.5)
>>> hist.count
1

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import math
import statistics
import threading

# =============================================================================
# Classes
# =============================================================================


class metrics_histogram:
    """
    Histogram metric for value distributions.

    Attributes:
        name: Metric name.
        count: Number of observations.
        sum: Sum of all values.

    Examples:
        >>> hist = metrics_histogram("latency")
        >>> hist.observe(1.0)
        >>> hist.observe(2.0)
        >>> hist.observe(3.0)
        >>> hist.mean
        2.0
    """

    def __init__(self, name: str) -> None:
        """
        Initialize histogram.

        Args:
            name: Metric name.
        """
        self.name = name
        self._values: list[float] = []
        self._lock = threading.Lock()

    @property
    def count(self) -> int:
        """Get number of observations."""
        return len(self._values)

    @property
    def sum(self) -> float:
        """Get sum of all values."""
        return sum(self._values)

    @property
    def mean(self) -> float:
        """Get mean of values."""
        if not self._values:
            return 0.0
        return statistics.mean(self._values)

    @property
    def median(self) -> float:
        """Get median of values."""
        if not self._values:
            return 0.0
        return statistics.median(self._values)

    def observe(self, value: float) -> None:
        """
        Record observation.

        Args:
            value: Value to observe (not NaN).

        Raises:
            ValueError: If value is NaN.

        Examples:
            >>> hist = metrics_histogram("size")
            >>> hist.observe(100)
            >>> hist.observe(200)
            >>> hist.count
            2
        """
        if math.isnan(value):
            raise ValueError("Histogram cannot observe NaN")
        with self._lock:
            self._values.append(value)

    def percentile(self, p: float) -> float:
        """
        Calculate a percentile with linear interpolation.

        Uses the same method as NumPy's default (``linear``): the value at
        rank ``p / 100 * (n - 1)`` of the sorted observations,
        interpolated between neighbours. ``0`` is the minimum and ``100``
        the maximum.

        Args:
            p: Percentile in ``[0, 100]``.

        Returns:
            Value at percentile, or 0.0 without observations.

        Raises:
            ValueError: If ``p`` is outside ``[0, 100]`` or NaN.

        Examples:
            >>> hist = metrics_histogram("values")
            >>> for i in range(1, 101):
            ...     hist.observe(i)
            >>> hist.percentile(50)
            50.5
            >>> hist.percentile(100)
            100.0
        """
        if not 0 <= p <= 100:
            raise ValueError(f"percentile must be within [0, 100], got {p!r}")
        with self._lock:
            ordered = sorted(self._values)
        if not ordered:
            return 0.0
        rank = p / 100 * (len(ordered) - 1)
        low = math.floor(rank)
        high = min(low + 1, len(ordered) - 1)
        fraction = rank - low
        if fraction == 0 or ordered[low] == ordered[high]:
            # Also keeps two equal infinities from giving inf - inf = NaN.
            return float(ordered[low])
        return float(ordered[low] + (ordered[high] - ordered[low]) * fraction)

    def reset(self) -> None:
        """Clear all observations."""
        with self._lock:
            self._values.clear()

    def __repr__(self) -> str:
        """Return string representation."""
        return f"{self.name}: count={self.count}, " f"mean={self.mean:.2f}"


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["metrics_histogram"]
