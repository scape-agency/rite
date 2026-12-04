# =============================================================================
# Test: http_parse_retry_after
# =============================================================================

"""
Tests for rite.net.http.http_parse_retry_after.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timezone
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.http.http_parse_retry_after import http_parse_retry_after

# =============================================================================
# Test Functions
# =============================================================================

_NOW = datetime(2026, 12, 4, 12, 0, tzinfo=timezone.utc)


@pytest.mark.parametrize(
    "value,expected",
    [
        ("120", 120.0),
        (" 0 ", 0.0),
        ("Fri, 04 Dec 2026 12:01:00 GMT", 60.0),
        ("Fri, 04 Dec 2026 11:00:00 GMT", 0.0),
        ("soon", 0.0),
        ("-5", 0.0),
        ("1.5", 0.0),
        ("²", 0.0),
        ("５", 0.0),
        ("", 0.0),
        (None, 0.0),
        (120, 0.0),
    ],
)
def test_http_parse_retry_after(value: Any, expected: float) -> None:
    """Seconds or an HTTP date; unreadable values give the default."""
    assert http_parse_retry_after(value, now=_NOW) == expected


def test_http_parse_retry_after_default_and_naive_now() -> None:
    """The default is configurable; a naive now is UTC; now defaults."""
    assert http_parse_retry_after("junk", default=5.0) == 5.0
    naive = datetime(2026, 12, 4, 12, 0)
    assert (
        http_parse_retry_after("Fri, 04 Dec 2026 12:00:30 GMT", now=naive)
        == 30.0
    )
    assert http_parse_retry_after("Thu, 01 Jan 1970 00:00:00 GMT") == 0.0
