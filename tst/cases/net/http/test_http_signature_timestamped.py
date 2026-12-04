# =============================================================================
# Test: http_signature_timestamped_sign / _verify
# =============================================================================

"""
Tests for rite.net.http.http_signature_timestamped_sign and _verify.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import hashlib
import hmac
from typing import Any
from unittest.mock import patch

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.http.http_signature_timestamped_sign import (
    http_signature_timestamped_sign,
)
from rite.net.http.http_signature_timestamped_verify import (
    http_signature_timestamped_verify,
)

# =============================================================================
# Test Functions
# =============================================================================

_T = 1700000000


def test_sign_matches_stripe_scheme() -> None:
    """The v1 value is HMAC-SHA256 of "<t>.<body>"."""
    expected = hmac.new(b"whsec", b"1700000000.{}", hashlib.sha256).hexdigest()
    assert http_signature_timestamped_sign("whsec", b"{}", _T) == (
        f"t={_T},v1={expected}"
    )
    assert http_signature_timestamped_sign(b"whsec", "{}", str(_T)) == (
        f"t={_T},v1={expected}"
    )


def test_sign_several_secrets_and_default_time() -> None:
    """One v1 per secret, in order; the timestamp defaults to now."""
    header = http_signature_timestamped_sign(["new", "", "old"], b"x", 5)
    assert header.count("v1=") == 2
    with patch(
        "rite.net.http.http_signature_timestamped_sign.time.time",
        return_value=42.9,
    ):
        assert http_signature_timestamped_sign("s", b"x").startswith("t=42,")


@pytest.mark.parametrize(
    "secret,timestamp",
    [
        ("", 1),
        ([], 1),
        ([""], 1),
        ("s", -1),
        ("s", "1.5"),
        ("s", "x"),
        ("s", True),
    ],
)
def test_sign_rejects_bad_input(secret: Any, timestamp: Any) -> None:
    """No secret or a bad timestamp raises ValueError."""
    with pytest.raises(ValueError):
        http_signature_timestamped_sign(secret, b"x", timestamp)


def test_verify_round_trip_and_rotation() -> None:
    """A fresh signature verifies; any secret of several matches."""
    header = http_signature_timestamped_sign("s", b"{}", _T)
    assert http_signature_timestamped_verify("s", b"{}", header, now=_T + 299)
    assert http_signature_timestamped_verify("s", "{}", header, now=_T - 300)
    assert http_signature_timestamped_verify(
        ["new", "s"], b"{}", header, now=_T
    )
    rotated = http_signature_timestamped_sign(["new", "old"], b"{}", _T)
    assert http_signature_timestamped_verify("old", b"{}", rotated, now=_T)
    with patch(
        "rite.net.http.http_signature_timestamped_verify.time.time",
        return_value=float(_T),
    ):
        assert http_signature_timestamped_verify("s", b"{}", header)


@pytest.mark.security
@pytest.mark.parametrize(
    "secret,body,header,now",
    [
        ("s", b"{}", None, _T),
        ("", b"{}", "good", _T),
        ([], b"{}", "good", _T),
        ("other", b"{}", "good", _T),
        ("s", b"{ }", "good", _T),
        ("s", 42, "good", _T),
        ("s", b"{}", "good", _T + 301),
        ("s", b"{}", "good", float("nan")),
        ("s", b"{}", "", _T),
        ("s", b"{}", "v1=abc", _T),
        ("s", b"{}", f"t={_T}", _T),
        ("s", b"{}", f"t={_T},v1=", _T),
        ("s", b"{}", f"t=-{_T},v1=abc", _T),
        ("s", b"{}", f"t={_T}.0,v1=abc", _T),
        ("s", b"{}", "t=１,v1=abc", _T),
        ("s", b"{}", f"t={_T},v1=éé", _T),
        ("s", b"{}", 12345, _T),
    ],
)
def test_verify_fails_closed(
    secret: Any, body: Any, header: Any, now: float
) -> None:
    """Bad secrets, bodies, headers and stale times give False."""
    if header == "good":
        header = http_signature_timestamped_sign("s", b"{}", _T)
    assert (
        http_signature_timestamped_verify(secret, body, header, now=now)
        is False
    )


def test_verify_first_timestamp_wins() -> None:
    """A second t= cannot replace the signed one."""
    header = http_signature_timestamped_sign("s", b"{}", _T)
    assert http_signature_timestamped_verify(
        "s", b"{}", header + f",t={_T + 10000}", now=_T
    )
    assert not http_signature_timestamped_verify(
        "s", b"{}", f"t={_T + 10000}," + header, now=_T
    )
