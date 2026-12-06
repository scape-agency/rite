# =============================================================================
# Test: sanitize_text_redact_emails
# =============================================================================

"""
Tests for rite.text.sanitize.text_redact_emails.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import random
import re
import time

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.sanitize.sanitize_text_redact_emails import (
    EMAIL_REDACTED,
    text_redact_emails,
)

# =============================================================================
# Constants
# =============================================================================

#: The regular expression the sturnus copies used (quadratic).
_OLD = re.compile(r"[^\s<>\"',;:()]+@[^\s<>\"',;:()]+")

# =============================================================================
# Test Functions
# =============================================================================


def test_text_redact_emails_default() -> None:
    """The default replacement says an address was removed."""
    assert text_redact_emails("mail bob@x.org now") == (
        f"mail {EMAIL_REDACTED} now"
    )


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("<a@b>, (c@d); 'e@f'", "<R>, (R); 'R'"),
        ("@ a@ @b a@@ @@b a@b@", "@ a@ @b R R R"),
        ("x@y\u00a0z@w", "R\u00a0R"),
        ("", ""),
        (None, ""),
        (12, "12"),
    ],
)
def test_text_redact_emails(text: object, expected: str) -> None:
    """Address-like words are replaced whole."""
    assert text_redact_emails(text, replacement="R") == expected


def test_text_redact_emails_matches_old_pattern() -> None:
    """Same result as the regular expression it replaces."""
    rng = random.Random(7)
    alphabet = "a@ <>\"',;:()\n .x"
    for _ in range(5000):
        text = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 14)))
        assert text_redact_emails(text, replacement="R") == _OLD.sub("R", text)


@pytest.mark.parametrize(
    "text", ["a" * 60000, "a@" * 30000, "@" * 60000, ("x" * 99 + " ") * 600]
)
def test_text_redact_emails_is_linear(text: str) -> None:
    """60,000 characters take well under a second (the old one: many)."""
    started = time.perf_counter()
    text_redact_emails(text)
    assert time.perf_counter() - started < 0.5
