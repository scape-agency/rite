# =============================================================================
# Test: redact_secrets
# =============================================================================

"""
Tests for rite.text.sanitize.redact_secrets.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import time

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.sanitize.sanitize_redact_secrets import (
    redact_secrets,
    SECRET_WORDS,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_query_values_bearer_and_literals() -> None:
    """Secret query values, bearer tokens and literal secrets go."""
    text = (
        "https://x/?code=abc&state=s&access_token=t1 Bearer eyJhbGc.x.y key=1"
    )
    clean = redact_secrets(text, ["s3cret"])
    assert "abc" not in clean and "t1" not in clean and "eyJ" not in clean
    assert "state=s" in clean
    assert clean == (
        "https://x/?code=***&state=s&access_token=*** Bearer *** key=***"
    )
    assert redact_secrets("my s3cret", ["s3cret"]) == "my ***"


@pytest.mark.parametrize(
    "text, expected",
    [
        ("api_key=abc", "api_key=***"),
        ("X-Api-Key=abc", "X-Api-Key=***"),
        ("PASSWORD=hunter2&user=ada", "PASSWORD=***&user=ada"),
        ("a=1;client.secret=x;b=2", "a=1;client.secret=***;b=2"),
        ("sig=1&signature=ab%2F#frag", "sig=1&signature=***#frag"),
        ("a=token=xyz", "a=token=***"),
        ("Authorization=Basic", "Authorization=***"),
        ("authorization: bearer abc.def", "authorization: bearer ***"),
        ("page=2&sort=name", "page=2&sort=name"),
        ("keyless text", "keyless text"),
        ("", ""),
    ],
)
def test_parameters(text: str, expected: str) -> None:
    """Names holding a secret word, any case; other names stay."""
    assert redact_secrets(text) == expected


def test_literal_secrets() -> None:
    """Short, empty and None secrets are skipped; longest first."""
    assert redact_secrets("abc abcdef", ["abc"]) == "abc abcdef"
    assert redact_secrets("x", ["", None]) == "x"
    assert redact_secrets("abcd abcdefgh", ["abcd", "abcdefgh"]) == "*** ***"
    assert redact_secrets("pin 12", ["12"], min_length=2) == "pin ***"


def test_options() -> None:
    """Words, mask and non-text input."""
    assert redact_secrets("pin=1234&code=9", words=("pin",)) == (
        "pin=***&code=9"
    )
    assert redact_secrets("code=9", words=()) == "code=9"
    assert redact_secrets("token=9", mask="[x]") == "token=[x]"
    assert redact_secrets(42) == "42"
    assert "code" in SECRET_WORDS


def test_linear_on_long_names() -> None:
    """A long run of name characters without '=' does not backtrack."""
    started = time.perf_counter()
    redact_secrets("a" * 20_000 + "key")
    assert time.perf_counter() - started < 1.0
