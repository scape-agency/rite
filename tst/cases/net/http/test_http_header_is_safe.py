# =============================================================================
# Test: http_header_is_safe
# =============================================================================

"""
Tests for rite.net.http.http_header_is_safe.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.http.http_header_is_safe import http_header_is_safe

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("X-Mailer", True),
        ("text/plain; charset=utf-8", True),
        ("tab\tok", True),
        ("caf\u00e9", True),
        ("a\rb", False),
        ("a\nb", False),
        ("a\x00b", False),
        ("x\r\nSet-Cookie: a=b", False),
        (b"plain", True),
        (bytearray(b"a\nb"), False),
        (b"a\x00", False),
        (42, True),
        (None, True),
    ],
)
def test_http_header_is_safe(value: object, expected: bool) -> None:
    """CR, LF and NUL make a header unsafe."""
    assert http_header_is_safe(value) is expected
