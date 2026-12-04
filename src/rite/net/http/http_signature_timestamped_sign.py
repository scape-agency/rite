# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Signature Timestamped Sign
===============================

Sign a webhook body the Stripe way: ``t=<unix time>,v1=<hex HMAC-SHA256
of "<t>.<body>">``.

Examples
--------
>>> from rite.net.http import http_signature_timestamped_sign
>>> http_signature_timestamped_sign("s", b"{}", 1700000000)[:13]
't=1700000000,'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Sequence
import hashlib
import hmac
import time

# =============================================================================
# Functions
# =============================================================================


def _secrets(secret: str | bytes | Sequence[str | bytes]) -> list[bytes]:
    """
    Return ``secret`` as a list of non-empty byte keys.

    Args:
        secret: One secret or several.

    Returns:
        The keys (empty ones dropped).
    """
    items = [secret] if isinstance(secret, (str, bytes)) else list(secret)
    keys = [
        item.encode("utf-8") if isinstance(item, str) else bytes(item)
        for item in items
    ]
    return [key for key in keys if key]


def http_signature_timestamped_sign(
    secret: str | bytes | Sequence[str | bytes],
    body: bytes | str,
    timestamp: int | str | None = None,
) -> str:
    """
    Return the ``t=<timestamp>,v1=<hmac>[,v1=<hmac>…]`` header for ``body``.

    The HMAC-SHA256 covers ``b"<timestamp>." + body``, so a receiver can
    refuse old (replayed) requests; see
    :func:`http_signature_timestamped_verify`. Compatible with Stripe's
    ``Stripe-Signature`` v1 scheme.

    Args:
        secret: The shared secret, or several (the current one first, then
            a rotated one still in its grace period): one ``v1`` each.
        body: The raw body exactly as sent (text is UTF-8 encoded).
        timestamp: Unix time in whole seconds (int or digits); defaults to
            now.

    Returns:
        The signature header value.

    Raises:
        ValueError: No non-empty secret, or a timestamp that is not a
            non-negative whole number.

    Example:
        >>> header = http_signature_timestamped_sign(["new", "old"], b"x", 5)
        >>> header.count("v1=")
        2
    """
    keys = _secrets(secret)
    if not keys:
        raise ValueError("at least one non-empty secret is needed to sign")
    if timestamp is None:
        timestamp = int(time.time())
    if isinstance(timestamp, bool):
        raise ValueError("the timestamp must be a whole number")
    stamp = str(timestamp) if isinstance(timestamp, int) else timestamp
    if not (stamp.isascii() and stamp.isdigit()):
        raise ValueError("the timestamp must be a non-negative whole number")
    payload = body.encode("utf-8") if isinstance(body, str) else bytes(body)
    signed = stamp.encode("ascii") + b"." + payload
    parts = [f"t={stamp}"]
    for key in keys:
        parts.append("v1=" + hmac.new(key, signed, hashlib.sha256).hexdigest())
    return ",".join(parts)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_signature_timestamped_sign"]
