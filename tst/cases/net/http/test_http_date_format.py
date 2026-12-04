# =============================================================================
# Test: http_date_format
# =============================================================================

"""
Tests for rite.net.http.http_date_format.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timedelta, timezone
from typing import Any
from unittest.mock import patch

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.http.http_date_format import http_date_format
from rite.net.http.http_date_parse import http_date_parse

# =============================================================================
# Test Functions
# =============================================================================


def test_http_date_format_values() -> None:
    """Datetimes and timestamps format as IMF-fixdate in GMT."""
    aware = datetime(1994, 11, 6, 8, 49, 37, 999, tzinfo=timezone.utc)
    assert http_date_format(aware) == "Sun, 06 Nov 1994 08:49:37 GMT"
    plus_two = aware.astimezone(timezone(timedelta(hours=2)))
    assert http_date_format(plus_two) == "Sun, 06 Nov 1994 08:49:37 GMT"
    assert http_date_format(datetime(2026, 12, 4, 12, 0)) == (
        "Fri, 04 Dec 2026 12:00:00 GMT"
    )
    assert http_date_format(0) == "Thu, 01 Jan 1970 00:00:00 GMT"
    assert http_date_format(784111777.5) == "Sun, 06 Nov 1994 08:49:37 GMT"


def test_http_date_format_now_and_round_trip() -> None:
    """None means now; the result parses back."""
    with patch("rite.net.http.http_date_format.time.time", return_value=0.0):
        assert http_date_format() == "Thu, 01 Jan 1970 00:00:00 GMT"
    text = http_date_format()
    assert http_date_parse(text) is not None


@pytest.mark.parametrize("value", [float("nan"), float("inf"), 1e20])
def test_http_date_format_bad_numbers(value: float) -> None:
    """Non-finite and out-of-range numbers raise ValueError."""
    with pytest.raises(ValueError):
        http_date_format(value)


@pytest.mark.parametrize("value", [True, "now", object()])
def test_http_date_format_bad_types(value: Any) -> None:
    """Other types raise TypeError."""
    with pytest.raises(TypeError):
        http_date_format(value)
