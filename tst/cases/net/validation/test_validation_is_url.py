# =============================================================================
# Test: validation_is_url
# =============================================================================

"""
Tests for rite.net.validation.validation_is_url.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.validation.validation_is_url import (
    validation_is_url,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "url,require_scheme,expected",
    [
        ("https://example.com", True, True),
        ("http://example.com", True, True),
        ("https://sub.example.com", True, True),
        ("https://example.com:8080", True, True),
        ("https://example.com/path", True, True),
        ("https://localhost", True, True),
        ("https://192.168.1.1", True, True),
        ("not a url", True, False),
        ("ftp://example.com", True, False),
        ("example.com", True, False),
        ("example.com", False, True),
        ("sub.example.com/path", False, True),
        ("", True, False),
        ("https://", True, False),
        ("https://example.com\n", True, False),
        ("https://example.com/a b", True, False),
        ("https://exa mple.com", True, False),
        ("https://example.com/\x00", True, False),
        ("http://[2001:db8::1]:8080/x", True, True),
        ("http://[2001:db8::1", True, False),
        ("http://[::1]", True, True),
        ("https://example.com:0", True, False),
        ("https://example.com:65536", True, False),
        ("https://example.com:abc", True, False),
        ("https://user:pw@example.com/", True, True),
        ("https://example.museum", True, True),
        ("https://example.photography", True, True),
        ("https://example.xn--p1ai", True, True),
        ("https://bücher.example", True, True),
        ("https://example.123", True, False),
        ("https://-bad-.example.com", True, False),
        ("https://exa_mple.com", True, False),
        ("https://" + "a" * 64 + ".com", True, False),
        ("https://" + "a." * 127 + "com", True, False),
        ("https://\u2603\u2603.\u2603", True, True),
        ("https://" + "\u00fc" * 60 + ".com", True, False),
        ("https://intranet", True, False),
        ("https://example.com.", True, True),
        ("https://ex\\ample.com", True, False),
        ("javascript:alert(1)", True, False),
        ("http://example.com", False, True),
        ("ftp://example.com", False, False),
    ],
)
def test_validation_is_url(
    url: str, require_scheme: bool, expected: bool
) -> None:
    """Test validation_is_url() with various URL formats.

    Args:
        url: URL to validate.
        require_scheme: Whether scheme is required.
        expected: Whether URL is valid.
    """
    result = validation_is_url(url, require_scheme=require_scheme)
    assert result == expected


def test_validation_is_url_require_https_and_types() -> None:
    """require_https refuses http; non-text is never a URL."""
    assert validation_is_url("https://example.com", require_https=True)
    assert not validation_is_url("http://example.com", require_https=True)
    assert validation_is_url(
        "example.com", require_scheme=False, require_https=True
    )
    assert not validation_is_url(None)
    assert not validation_is_url(b"https://example.com")
