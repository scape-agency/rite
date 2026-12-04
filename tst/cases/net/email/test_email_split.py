# =============================================================================
# Test: email_split
# =============================================================================

"""
Tests for rite.net.email.email_split.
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
from rite.net.email.email_split import email_split

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "email,expected",
    [
        ("Ann@Example.org", ("Ann", "example.org")),
        (" ann@example.org. ", ("ann", "example.org")),
        ('"a@b"@example.org', ('"a@b"', "example.org")),
        ("a@b@c.org", ("a@b", "c.org")),
        ("josé@bücher.de", ("josé", "bücher.de")),
        ("no-at-sign", None),
        ("@example.org", None),
        ("ann@", None),
        ("ann@.", None),
        ("", None),
        (None, None),
        (b"ann@example.org", None),
    ],
)
def test_email_split(email: Any, expected: Any) -> None:
    """Splits on the last @; the domain is lower-cased."""
    assert email_split(email) == expected
