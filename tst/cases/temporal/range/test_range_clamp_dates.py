# =============================================================================
# Test: range_clamp_dates
# =============================================================================

"""
Tests for rite.temporal.range.range_clamp_dates.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.range.range_clamp_dates import range_clamp_dates

# =============================================================================
# Test Functions
# =============================================================================

LOW = date(2023, 1, 1)
HIGH = date(2024, 12, 31)


def test_range_clamp_dates_swaps() -> None:
    """A reversed pair is put in order."""
    assert range_clamp_dates(date(2024, 3, 1), date(2024, 1, 1)) == (
        date(2024, 1, 1),
        date(2024, 3, 1),
    )


def test_range_clamp_dates_no_swap() -> None:
    """swap=False only clamps."""
    assert range_clamp_dates(
        date(2024, 3, 1), date(2024, 1, 1), swap=False
    ) == (date(2024, 3, 1), date(2024, 1, 1))


@pytest.mark.parametrize(
    "since, until, expected",
    [
        (date(2020, 1, 1), date(2024, 6, 30), (LOW, date(2024, 6, 30))),
        (date(2024, 1, 1), date(2030, 1, 1), (date(2024, 1, 1), HIGH)),
        (date(2010, 1, 1), date(2011, 1, 1), (LOW, LOW)),
        (date(2030, 1, 1), date(2031, 1, 1), (HIGH, HIGH)),
        (
            date(2024, 2, 1),
            date(2024, 3, 1),
            (date(2024, 2, 1), date(2024, 3, 1)),
        ),
    ],
)
def test_range_clamp_dates_bounds(
    since: date, until: date, expected: tuple[date, date]
) -> None:
    """Both ends are kept within the bounds."""
    assert (
        range_clamp_dates(since, until, minimum=LOW, maximum=HIGH) == expected
    )


def test_range_clamp_dates_max_days() -> None:
    """A long period is shortened from the start; the end is kept."""
    assert range_clamp_dates(
        date(2024, 1, 1), date(2024, 12, 31), max_days=7
    ) == (date(2024, 12, 25), date(2024, 12, 31))
    assert range_clamp_dates(
        date(2024, 1, 1), date(2024, 1, 7), max_days=7
    ) == (date(2024, 1, 1), date(2024, 1, 7))
    assert range_clamp_dates(
        date(2024, 1, 1), date(2024, 1, 7), max_days=1
    ) == (date(2024, 1, 7), date(2024, 1, 7))


@pytest.mark.parametrize(
    "kwargs",
    [{"minimum": HIGH, "maximum": LOW}, {"max_days": 0}, {"max_days": -3}],
)
def test_range_clamp_dates_bad_arguments(kwargs: dict[str, object]) -> None:
    """Reversed bounds and a max_days below 1 raise."""
    with pytest.raises(ValueError):
        range_clamp_dates(LOW, HIGH, **kwargs)  # type: ignore[arg-type]
