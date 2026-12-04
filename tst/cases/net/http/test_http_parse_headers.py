# =============================================================================
# Test: http_parse_headers
# =============================================================================

"""
Tests for rite.net.http.http_parse_headers.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.http.http_parse_headers import (
    http_parse_headers,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_http_parse_headers_single() -> None:
    """Test http_parse_headers with single header."""
    result = http_parse_headers("Content-Type: application/json")
    assert result == {"Content-Type": "application/json"}


def test_http_parse_headers_multiple() -> None:
    """Test http_parse_headers with multiple headers."""
    headers_str = "Content-Type: application/json\r\nHost: example.com"
    result = http_parse_headers(headers_str)
    assert result["Content-Type"] == "application/json"
    assert result["Host"] == "example.com"


def test_http_parse_headers_with_spaces() -> None:
    """Test http_parse_headers handles spaces correctly."""
    result = http_parse_headers("  User-Agent  :  Mozilla/5.0  ")
    assert result["User-Agent"] == "Mozilla/5.0"


def test_http_parse_headers_empty_string() -> None:
    """Test http_parse_headers with empty string."""
    result = http_parse_headers("")
    assert result == {}


def test_http_parse_headers_no_colon() -> None:
    """Test http_parse_headers skips lines without colons."""
    headers_str = (
        "Content-Type: application/json\r\nInvalidLine\r\nHost: example.com"
    )
    result = http_parse_headers(headers_str)
    assert "InvalidLine" not in result
    assert result["Content-Type"] == "application/json"


def test_http_parse_headers_multiple_colons() -> None:
    """Test http_parse_headers handles values with colons."""
    result = http_parse_headers("Authorization: Bearer token:with:colons")
    assert result["Authorization"] == "Bearer token:with:colons"


def test_http_parse_headers_bare_newlines() -> None:
    """Bare \\n line endings split lines too."""
    result = http_parse_headers("A: 1\nB: 2\r\nC: 3")
    assert result == {"A": "1", "B": "2", "C": "3"}


def test_http_parse_headers_repeated_headers_combine() -> None:
    """Repeated names (any case) combine; the first spelling is kept."""
    result = http_parse_headers("Accept: a\naccept: b\nACCEPT: c")
    assert result == {"Accept": "a, b, c"}


def test_http_parse_headers_folding_and_junk() -> None:
    """Folded lines continue; request lines and bad names are skipped."""
    raw = (
        "GET http://example.com/ HTTP/1.1\r\n"
        "X-Long: one\r\n"
        "\t two\r\n"
        "   \r\n"
        "Bad Name: x\r\n"
        " orphan fold\r\n"
        ": empty\r\n"
        "X-Empty:\r\n"
    )
    assert http_parse_headers(raw) == {"X-Long": "one two", "X-Empty": ""}


def test_http_parse_headers_leading_fold_without_header() -> None:
    """A fold before any header is parsed as a line of its own."""
    assert http_parse_headers(" A: 1") == {"A": "1"}
