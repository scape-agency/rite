# =============================================================================
# Docstring
# =============================================================================

"""
Math Solve Linear
=================

Solve a small square linear system ``A x = b`` (no numpy).

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Sequence

# =============================================================================
# Functions
# =============================================================================


def math_solve_linear(
    matrix: Sequence[Sequence[float]],
    rhs: Sequence[float],
    *,
    tolerance: float = 1e-12,
) -> list[float] | None:
    """
    Solve ``matrix @ x = rhs`` by Gaussian elimination.

    Partial pivoting keeps it stable for the small systems this is
    meant for (trilateration, fitting a few parameters). The system
    counts as singular when a pivot is at most ``tolerance`` times the
    largest entry of ``matrix``, so the test does not depend on the
    units (a system in millimetres is as solvable as one in
    kilometres).

    Args:
        matrix: The ``n`` by ``n`` coefficients, row by row.
        rhs: The ``n`` right-hand sides.
        tolerance: The relative pivot threshold.

    Returns:
        The solution ``x``, or ``None`` for a singular system.

    Raises:
        ValueError: When ``matrix`` is not square or ``rhs`` does not
            fit it.

    Examples:
        >>> math_solve_linear([[1, 1], [1, -1]], [3, 1])
        [2.0, 1.0]
        >>> math_solve_linear([[1, 2], [2, 4]], [1, 2]) is None
        True
    """
    size = len(rhs)
    if len(matrix) != size or any(len(row) != size for row in matrix):
        raise ValueError("matrix must be square and match rhs")
    rows = [
        [float(v) for v in row] + [float(rhs[i])]
        for i, row in enumerate(matrix)
    ]
    scale = max((abs(v) for row in rows for v in row[:size]), default=0.0)
    limit = tolerance * scale
    for col in range(size):
        pivot = max(range(col, size), key=lambda r: abs(rows[r][col]))
        if scale == 0.0 or abs(rows[pivot][col]) <= limit:
            return None
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(size):
            if r != col:
                factor = rows[r][col] / rows[col][col]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[col])]
    return [rows[i][size] / rows[i][i] for i in range(size)]


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["math_solve_linear"]
