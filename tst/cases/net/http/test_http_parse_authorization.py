# =============================================================================
# Test: http_parse_authorization
# =============================================================================

"""
Tests for rite.net.http.http_parse_authorization.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.http.http_parse_authorization import http_parse_authorization

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "header,expected",
    [
        ("Bearer abc.def", ("bearer", "abc.def")),
        ("BEARER   abc ", ("bearer", "abc")),
        ("Bearer\tabc", ("bearer", "abc")),
        ("Basic dXNlcjpwYXNz", ("basic", "dXNlcjpwYXNz")),
        ("Digest a=1, b=2", ("digest", "a=1, b=2")),
        (b"Bearer t\xe9", ("bearer", "té")),
        ("Bearer", ("", "")),
        ("Bearer   ", ("", "")),
        ("", ("", "")),
        (None, ("", "")),
        (42, ("", "")),
    ],
)
def test_http_parse_authorization(
    header: Any, expected: tuple[str, str]
) -> None:
    """Scheme is lower-cased; credentials are stripped."""
    assert http_parse_authorization(header) == expected
