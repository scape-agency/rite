# =============================================================================
# Test: ip_resolve_public
# =============================================================================

"""
Tests for rite.net.ip.ip_resolve_public.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import socket
from unittest.mock import patch

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.ip.ip_resolve_public import ip_resolve_public
from rite.net.ip.ip_unsafe_address_error import UnsafeAddressError

# =============================================================================
# Test Functions
# =============================================================================


def test_literal_public() -> None:
    """A public literal passes without a lookup."""

    def resolver(host: str, port: int | None) -> list[str]:
        raise AssertionError("a literal must not be resolved")

    assert ip_resolve_public("93.184.216.34", resolver=resolver) == [
        "93.184.216.34"
    ]
    assert ip_resolve_public("[2606:4700::1111]", 443, resolver=resolver) == [
        "2606:4700::1111"
    ]


@pytest.mark.security
@pytest.mark.parametrize(
    "host", ["127.0.0.1", "[::1]", "169.254.169.254", "::ffff:10.0.0.1"]
)
def test_literal_private_refused(host: str) -> None:
    """A private literal is refused."""
    with pytest.raises(UnsafeAddressError, match="non-public"):
        ip_resolve_public(host)


def test_resolver_dedupes_and_strips_zone() -> None:
    """Answers are deduplicated in order, zones removed."""
    answers = ["8.8.8.8", "2606:4700::1111", "8.8.8.8"]
    assert ip_resolve_public(
        "dns.test", 53, resolver=lambda h, p: answers
    ) == [
        "8.8.8.8",
        "2606:4700::1111",
    ]


@pytest.mark.security
def test_mixed_answers_refused() -> None:
    """One private answer refuses the whole name (DNS rebinding)."""
    with pytest.raises(UnsafeAddressError, match=r"non-public address \(10"):
        ip_resolve_public(
            "rebind.test", resolver=lambda h, p: ["8.8.8.8", "10.0.0.1"]
        )


def test_allow_private() -> None:
    """allow_private skips the public rule but still validates."""
    assert ip_resolve_public(
        "db.internal",
        resolver=lambda h, p: ["10.0.0.5", "fe80::1%eth0"],
        allow_private=True,
    ) == ["10.0.0.5", "fe80::1"]


@pytest.mark.parametrize("host", ["", "   ", None, "[]"])
def test_no_host(host: str | None) -> None:
    """An empty host is refused."""
    with pytest.raises(UnsafeAddressError, match="no host"):
        ip_resolve_public(host)  # type: ignore[arg-type]


def test_empty_and_invalid_answers() -> None:
    """Nothing, or a non-address, is refused."""
    with pytest.raises(UnsafeAddressError, match="did not resolve"):
        ip_resolve_public("x.test", resolver=lambda h, p: [])
    with pytest.raises(UnsafeAddressError, match="invalid address"):
        ip_resolve_public("x.test", resolver=lambda h, p: ["not-an-ip"])


@pytest.mark.parametrize(
    "error", [OSError("boom"), UnicodeError("idna"), ValueError("bad")]
)
def test_resolver_errors(error: Exception) -> None:
    """Resolver failures become UnsafeAddressError."""

    def resolver(host: str, port: int | None) -> list[str]:
        raise error

    with pytest.raises(UnsafeAddressError, match="cannot resolve"):
        ip_resolve_public("x.test", resolver=resolver)


def test_system_resolver() -> None:
    """The default resolver uses getaddrinfo (mocked: no network)."""
    infos = [
        (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("8.8.4.4", 443)),
        (
            socket.AF_INET6,
            socket.SOCK_STREAM,
            6,
            "",
            ("2001:4860::8844", 443, 0, 0),
        ),
    ]
    with patch(
        "rite.net.ip.ip_resolve_public.socket.getaddrinfo", return_value=infos
    ) as mocked:
        assert ip_resolve_public("dns.google", 443) == [
            "8.8.4.4",
            "2001:4860::8844",
        ]
    mocked.assert_called_once_with("dns.google", 443, type=socket.SOCK_STREAM)
    with patch(
        "rite.net.ip.ip_resolve_public.socket.getaddrinfo",
        side_effect=socket.gaierror("nope"),
    ):
        with pytest.raises(UnsafeAddressError):
            ip_resolve_public("nope.invalid")
