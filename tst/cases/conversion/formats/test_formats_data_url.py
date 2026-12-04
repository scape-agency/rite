# =============================================================================
# Test: formats_data_url_encode / formats_data_url_decode
# =============================================================================

"""
Tests for rite.conversion.formats.formats_data_url_encode and
formats_data_url_decode.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.formats.formats_data_url_decode import (
    formats_data_url_decode,
)
from rite.conversion.formats.formats_data_url_encode import (
    formats_data_url_encode,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_encode() -> None:
    """Explicit, sniffed and default MIME types."""
    assert formats_data_url_encode(b"hi", "text/plain") == (
        "data:text/plain;base64,aGk="
    )
    assert formats_data_url_encode(b"hi", " text/plain; charset=utf-8 ") == (
        "data:text/plain; charset=utf-8;base64,aGk="
    )
    assert formats_data_url_encode(b"\x89PNG\r\n\x1a\n").startswith(
        "data:image/png;base64,"
    )
    assert formats_data_url_encode(bytearray(b"??")).startswith(
        "data:application/octet-stream;base64,"
    )
    assert formats_data_url_encode(b"??", default_mime="x/y").startswith(
        "data:x/y;"
    )


@pytest.mark.parametrize("mime", ["text/plain,x", "text/\nplain", "a\x00b"])
def test_encode_refuses_bad_mime(mime: str) -> None:
    """A MIME type with a comma or control character raises."""
    with pytest.raises(ValueError, match="invalid MIME type"):
        formats_data_url_encode(b"x", mime)


def test_round_trip() -> None:
    """Encoding then decoding gives the type and bytes back."""
    url = formats_data_url_encode(
        b"\x00\x01binary", "Application/Octet-Stream"
    )
    assert formats_data_url_decode(url) == (
        "application/octet-stream",
        b"\x00\x01binary",
    )


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("data:image/png;base64,iVBORw==", ("image/png", b"\x89PNG")),
        ("DATA:IMAGE/PNG;BASE64,iVBORw", ("image/png", b"\x89PNG")),
        ("data:image/png;base64,iVBO\nRw==", ("image/png", b"\x89PNG")),
        ("data:,hello%20world", ("text/plain", b"hello world")),
        ("data:;base64,aGk=", ("text/plain", b"hi")),
        ("data:text/plain;charset=utf-8,%C3%A9", ("text/plain", b"\xc3\xa9")),
        ("data:text/csv;charset=utf-8;base64,YSxi", ("text/csv", b"a,b")),
        ("data:image/png;base64,", ("image/png", b"")),
    ],
)
def test_decode(url: str, expected: tuple[str, bytes]) -> None:
    """Valid data URLs decode to (mime, bytes)."""
    assert formats_data_url_decode(url) == expected


@pytest.mark.parametrize(
    "url",
    [
        "http://x/y.png",
        "data:image/png;base64",
        "data:image/png;base64,@@@",
        "data:image/png;base64,a",
        "data:image\n/png;base64,aGk=",
        "data:imagepng;base64,aGk=",
        "data:<script>/x,aGk=",
        None,
        b"data:,x",
    ],
)
def test_decode_invalid(url: object) -> None:
    """Malformed URLs give None."""
    assert formats_data_url_decode(url) is None  # type: ignore[arg-type]


def test_decode_size_limit() -> None:
    """Payloads over max_bytes give None (checked before decoding)."""
    url = formats_data_url_encode(b"x" * 100, "text/plain")
    assert formats_data_url_decode(url, max_bytes=100) is not None
    assert formats_data_url_decode(url, max_bytes=99) is None
    assert formats_data_url_decode(url, max_bytes=10) is None
    plain = "data:," + "a" * 50
    assert formats_data_url_decode(plain, max_bytes=50) is not None
    assert formats_data_url_decode(plain, max_bytes=49) is None
    assert formats_data_url_decode(plain, max_bytes=5) is None


def test_decode_allowed_types() -> None:
    """Types outside allowed_types give None."""
    url = "data:image/svg+xml;base64,PHN2Zz4="
    assert formats_data_url_decode(url, allowed_types={"image/png"}) is None
    assert formats_data_url_decode(url, allowed_types={"image/svg+xml"}) == (
        "image/svg+xml",
        b"<svg>",
    )
