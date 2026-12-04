# =============================================================================
# Docstring
# =============================================================================

"""
IP Resolve Public
=================

Resolve a host and require every address it resolves to to be public.

Examples
--------
>>> from rite.net.ip import ip_resolve_public
>>> ip_resolve_public("93.184.216.34")
['93.184.216.34']

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable, Iterable
import ipaddress
import socket

# Import | Local Modules
from .ip_is_public import ip_is_public
from .ip_unsafe_address_error import UnsafeAddressError

# =============================================================================
# Functions
# =============================================================================


def _system_resolver(host: str, port: int | None) -> list[str]:
    """
    Resolve ``host`` with ``socket.getaddrinfo`` (TCP answers only).

    Args:
        host: The host name.
        port: The port, or ``None``.

    Returns:
        The addresses, in resolver order.
    """
    infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    return [str(info[4][0]) for info in infos]


def _literal(
    text: str,
) -> ipaddress.IPv4Address | ipaddress.IPv6Address | None:
    """
    Parse ``text`` as a bare IP literal (no port), dropping an IPv6 zone.

    Args:
        text: The candidate.

    Returns:
        The address, or ``None`` when ``text`` is not exactly an address.
    """
    try:
        return ipaddress.ip_address(text.strip().split("%", 1)[0])
    except ValueError:
        return None


def ip_resolve_public(
    host: str,
    port: int | None = None,
    *,
    resolver: Callable[[str, int | None], Iterable[str]] | None = None,
    allow_private: bool = False,
) -> list[str]:
    """
    Resolve ``host`` and return its addresses, all of which must be public.

    An IP literal is checked as it is (brackets around an IPv6 literal are
    stripped). A name that resolves to a mix of public and non-public
    addresses is refused as a whole (DNS-rebinding defence). Connect to one
    of the returned addresses and never resolve the name again (see
    :func:`rite.net.request.request_open_public`), so a DNS answer that
    changes between the check and the connection cannot redirect the
    request.

    Args:
        host: Host name or IP literal.
        port: The port the caller will connect to (passed to the resolver).
        resolver: ``resolver(host, port)`` returns the addresses; defaults
            to ``socket.getaddrinfo``.
        allow_private: Skip the public-address rule (resolve only). For a
            host you run yourself; never set it from request data.

    Returns:
        The distinct addresses, in resolver order, zone suffixes removed,
        IPv4-mapped addresses kept as they are.

    Raises:
        UnsafeAddressError: The host is empty, does not resolve, resolves
            to nothing or to something that is not an IP address, or any
            address is not public.

    Example:
        >>> ip_resolve_public("127.0.0.1")
        Traceback (most recent call last):
        ...
        rite.net.ip.ip_unsafe_address_error.UnsafeAddressError: 127.0.0.1 resolves to a non-public address (127.0.0.1)
        >>> ip_resolve_public("db", resolver=lambda h, p: ["10.0.0.5"],
        ...                   allow_private=True)
        ['10.0.0.5']
    """
    name = str(host or "").strip()
    if name.startswith("[") and name.endswith("]"):
        name = name[1:-1]
    if not name:
        raise UnsafeAddressError("the URL has no host")
    if _literal(name) is not None:
        answers: list[str] = [name]
    else:
        lookup = resolver if resolver is not None else _system_resolver
        try:
            answers = [str(answer) for answer in lookup(name, port)]
        except (OSError, UnicodeError, ValueError) as error:
            raise UnsafeAddressError(
                f"cannot resolve {name}: {error}"
            ) from error
    if not answers:
        raise UnsafeAddressError(f"{name} did not resolve")
    found: list[str] = []
    for answer in answers:
        address = _literal(answer)
        if address is None:
            raise UnsafeAddressError(f"{name} resolves to an invalid address")
        if not allow_private and not ip_is_public(address):
            raise UnsafeAddressError(
                f"{name} resolves to a non-public address ({address})"
            )
        if str(address) not in found:
            found.append(str(address))
    return found


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["ip_resolve_public"]
