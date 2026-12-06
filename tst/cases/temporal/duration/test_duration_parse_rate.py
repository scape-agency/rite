# =============================================================================
# Test: duration_parse_rate
# =============================================================================

"""
Tests for rite.temporal.duration.duration_parse_rate.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.duration.duration_parse_rate import duration_parse_rate

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("rate", "expected"),
    [
        ("100/hour", (100, 3600)),
        ("5/h", (5, 3600)),
        ("5 / M", (5, 60)),
        ("60/min", (60, 60)),
        ("10/minutes", (10, 60)),
        ("1/s", (1, 1)),
        ("2/sec", (2, 1)),
        ("3/seconds", (3, 1)),
        ("4/hr", (4, 3600)),
        ("100/d", (100, 86400)),
        ("100/Days", (100, 86400)),
        ("0/min", (0, 60)),
        ("10/30", (10, 30)),
        ("  7/day  ", (7, 86400)),
        ("7/day\n", (7, 86400)),
        (None, None),
        ("", None),
        ("   ", None),
    ],
)
def test_duration_parse_rate(
    rate: str | None, expected: tuple[int, int] | None
) -> None:
    """Counts with named or numeric periods; blank means no limit."""
    assert duration_parse_rate(rate) == expected


@pytest.mark.parametrize(
    ("rate", "match"),
    [
        ("5/hello", "unknown period"),
        ("5/minutely", "expected"),
        ("5/0", "period is 0"),
        ("-1/m", "expected"),
        ("five/m", "expected"),
        ("٥/h", "expected"),
        ("5", "expected"),
        ("5/5min", "expected"),
        ("1" * 19 + "/m", "expected"),
        ("1.5/m", "expected"),
    ],
)
def test_duration_parse_rate_refuses(rate: str, match: str) -> None:
    """Typos raise ValueError instead of switching a limit off."""
    with pytest.raises(ValueError, match=match):
        duration_parse_rate(rate)


def test_duration_parse_rate_refuses_non_string() -> None:
    """A number raises TypeError."""
    with pytest.raises(TypeError, match="string"):
        duration_parse_rate(5)  # type: ignore[arg-type]
