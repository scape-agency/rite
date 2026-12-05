# =============================================================================
# Test: http_parse_etag
# =============================================================================

"""
Tests for rite.net.http.http_parse_etag.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.http.http_parse_etag import http_parse_etag

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ('"abc"', ("abc", False)),
        ('W/"abc"', ("abc", True)),
        ('  W/"abc"  ', ("abc", True)),
        ('""', ("", False)),
        ('W/""', ("", True)),
        ("abc", ("abc", False)),
        ("W/abc", ("abc", True)),
        ("*", ("*", False)),
        ('"a b"', ("a b", False)),
    ],
)
def test_http_parse_etag(value: str, expected: tuple[str, bool]) -> None:
    """One quote pair removed; W/ marks a weak tag."""
    assert http_parse_etag(value) == expected


@pytest.mark.parametrize(
    "value",
    ["", "   ", "W/", '"', '"open', 'close"', '""x""', '"a"b"', None, 5],
)
def test_http_parse_etag_refuses(value: object) -> None:
    """Empty, unbalanced or inner quotes, and non-text, give None."""
    assert http_parse_etag(value) is None
