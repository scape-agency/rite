# =============================================================================
# Test: http_date_parse
# =============================================================================

"""
Tests for rite.net.http.http_date_parse.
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
from rite.net.http.http_date_parse import http_date_parse

# =============================================================================
# Test Functions
# =============================================================================

_EXPECTED = datetime(1994, 11, 6, 8, 49, 37, tzinfo=timezone.utc)


@pytest.mark.parametrize(
    "value",
    [
        "Sun, 06 Nov 1994 08:49:37 GMT",
        "  Sun, 06 Nov 1994 08:49:37 GMT  ",
        "Sun, 06 Nov 1994 10:49:37 +0200",
        "Sun, 06 Nov 1994 08:49:37 -0000",
        "06 Nov 1994 08:49:37 UT",
    ],
)
def test_http_date_parse(value: str) -> None:
    """HTTP dates parse into aware UTC datetimes."""
    result = http_date_parse(value)
    assert result == _EXPECTED
    assert result is not None and result.tzinfo == timezone.utc


@pytest.mark.parametrize(
    "value",
    [
        None,
        "",
        "  ",
        "soon",
        "Sun, 06 Nov 1994",
        "Fri, 31 Dec 9999 23:59:59 -2359",
        42,
    ],
)
def test_http_date_parse_invalid(value: Any) -> None:
    """Non-dates and out-of-range dates give None."""
    assert http_date_parse(value) is None
