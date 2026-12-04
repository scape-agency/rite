# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Signature Timestamped Verify
=================================

Verify a ``t=<unix time>,v1=<hex HMAC-SHA256>`` webhook signature (the
Stripe scheme) with replay protection.

Examples
--------
>>> from rite.net.http import (
...     http_signature_timestamped_sign,
...     http_signature_timestamped_verify,
... )
>>> header = http_signature_timestamped_sign("s", b"{}", 1700000000)
>>> http_signature_timestamped_verify("s", b"{}", header, now=1700000010)
True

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
import math
import time
from typing import Any

# Import | Local Modules
from .http_signature_timestamped_sign import _secrets

# =============================================================================
# Functions
# =============================================================================


def http_signature_timestamped_verify(
    secret: str | bytes | Sequence[str | bytes],
    body: Any,
    header: Any,
    *,
    tolerance: float = 300,
    now: float | None = None,
) -> bool:
    """
    Return whether ``header`` signs ``body`` with ``secret`` and is fresh.

    The header is ``t=<unix time>,v1=<hex>[,v1=<hex>…]``. The timestamp
    must be ASCII digits within ``tolerance`` seconds of ``now`` (replay
    protection). Any matching ``v1`` is enough, and several receiver
    secrets may be given, so a secret rotation has a grace period.
    Comparisons are constant-time. Fails closed: no secret, a malformed
    header or non-text input give ``False``, never an exception.

    Args:
        secret: The shared secret, or several.
        body: The raw body as received (text is UTF-8 encoded; other
            types give ``False``).
        header: The signature header value.
        tolerance: Largest accepted clock difference, in seconds.
        now: Current Unix time; defaults to ``time.time()``.

    Returns:
        ``True`` when a signature matches and the timestamp is fresh.

    Example:
        >>> header = http_signature_timestamped_sign("s", b"{}", 1700000000)
        >>> http_signature_timestamped_verify("s", b"{}", header, now=1700009999)
        False
        >>> http_signature_timestamped_verify("other", b"{}", header,
        ...                                   now=1700000000)
        False
    """
    keys = _secrets(secret)
    if not keys or not isinstance(header, str):
        return False
    if not isinstance(body, (bytes, bytearray, str)):
        return False
    stamp: str | None = None
    signatures: list[bytes] = []
    for part in header.split(","):
        key, _, value = part.strip().partition("=")
        key, value = key.strip(), value.strip()
        if key == "t" and stamp is None:
            stamp = value
        elif key == "v1" and value:
            signatures.append(value.encode("utf-8"))
    if stamp is None or not (stamp.isascii() and stamp.isdigit()):
        return False
    if not signatures:
        return False
    current = time.time() if now is None else now
    if not math.isfinite(current) or abs(current - int(stamp)) > tolerance:
        return False
    payload = body.encode("utf-8") if isinstance(body, str) else bytes(body)
    signed = stamp.encode("ascii") + b"." + payload
    matched = False
    for secret_key in keys:
        expected = (
            hmac.new(secret_key, signed, hashlib.sha256).hexdigest().encode()
        )
        for signature in signatures:
            # No early exit: every comparison runs (constant work).
            matched = hmac.compare_digest(expected, signature) or matched
    return matched


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_signature_timestamped_verify"]
