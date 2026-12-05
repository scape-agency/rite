# =============================================================================
# Test: http_parse_range
# =============================================================================

"""
Tests for rite.net.http.http_parse_range.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.http.http_parse_range import http_parse_range

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("header", "size", "expected"),
    [
        ("bytes=0-99", 1000, (0, 99)),
        ("bytes=500-", 1000, (500, 999)),
        ("bytes=-500", 1000, (500, 999)),
        ("bytes=-5000", 1000, (0, 999)),
        ("bytes=900-2000", 1000, (900, 999)),
        ("bytes=999-999", 1000, (999, 999)),
        (" Bytes = 1 - 2 ", 1000, (1, 2)),
        ("BYTES=0-0", 1, (0, 0)),
        ("bytes=1000-", 1000, False),
        ("bytes=1000-1001", 1000, False),
        ("bytes=-0", 1000, False),
        ("bytes=-1", 0, False),
        ("bytes=0-", 0, False),
        (None, 1000, None),
        ("", 1000, None),
        ("bytes=-", 1000, None),
        ("bytes=5-1", 1000, None),
        ("bytes=0-1,5-9", 1000, None),
        ("items=0-1", 1000, None),
        ("bytes=a-b", 1000, None),
        ("bytes=0-1 x", 1000, None),
    ],
)
def test_parse_range(
    header: str | None, size: int, expected: tuple[int, int] | bool | None
) -> None:
    """One range: satisfiable, unsatisfiable (False) or ignored (None)."""
    assert http_parse_range(header, size) == expected
    assert type(http_parse_range(header, size)) is type(expected)
