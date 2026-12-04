# =============================================================================
# Test: email_domain
# =============================================================================

"""
Tests for rite.net.email.email_domain.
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
from rite.net.email.email_domain import email_domain

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "email,expected",
    [
        ("Ann@Example.ORG.", "example.org"),
        ("ann@Bücher.Example", "xn--bcher-kva.example"),
        ("a@b@Example.org", "example.org"),
        (" ann@example.org ", "example.org"),
        ("ann@[192.0.2.1]", ""),
        ("ann@exa mple.org", ""),
        ("ann@example.org/x", ""),
        ("ann@example.org:25", ""),
        ("ann@exa\\mple.org", ""),
        ("ann@exa\x00mple.org", ""),
        ("ann@exa\x7fmple.org", ""),
        ("ann@exa mple.org", ""),
        ("ann@" + "a" * 64 + ".org", ""),
        ("ann@", ""),
        ("not an address", ""),
        ("", ""),
        (None, ""),
        (42, ""),
    ],
)
def test_email_domain(email: Any, expected: str) -> None:
    """The domain is lower-case ASCII, or empty when unusable."""
    assert email_domain(email) == expected
