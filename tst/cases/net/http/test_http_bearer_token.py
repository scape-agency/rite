# =============================================================================
# Test: http_bearer_token
# =============================================================================

"""
Tests for rite.net.http.http_bearer_token.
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
from rite.net.http.http_bearer_token import http_bearer_token

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "header,expected",
    [
        ("Bearer abc.def", "abc.def"),
        ("bearer   tok ", "tok"),
        ("Basic dXNlcjpwYXNz", ""),
        ("Bearerx tok", ""),
        ("Token Bearer tok", ""),
        ("Bearer", ""),
        (None, ""),
    ],
)
def test_http_bearer_token(header: Any, expected: str) -> None:
    """Only a whole-word Bearer scheme gives a token."""
    assert http_bearer_token(header) == expected
