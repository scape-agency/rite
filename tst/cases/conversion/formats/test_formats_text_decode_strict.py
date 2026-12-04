# =============================================================================
# Test: formats_text_decode (byte order marks, strict, max_size)
# =============================================================================

"""
Tests for rite.conversion.formats.formats_text_decode with a UTF-16 or
UTF-32 byte order mark, ``strict=True`` and ``max_size``.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import codecs

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.formats.formats_text_decode import formats_text_decode
from rite.conversion.formats.formats_text_decode_error import (
    TextDecodeError,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize("strict", [False, True])
@pytest.mark.parametrize(
    "encoding", ["utf-16", "utf-16-le", "utf-16-be", "utf-32", "utf-32-be"]
)
def test_unicode_byte_order_marks(encoding: str, strict: bool) -> None:
    """A UTF-16/UTF-32 byte order mark picks the codec; it is dropped."""
    text = "naam\tplaats\nA\tB\n"
    if encoding.endswith(("16", "32")):
        data = text.encode(encoding)
    else:
        data = ("\ufeff" + text).encode(encoding)
    assert formats_text_decode(data, strict=strict) == text


def test_utf8_and_cp1252_when_strict() -> None:
    """Strict mode reads UTF-8 (BOM dropped) and falls back to cp1252."""
    assert formats_text_decode(b"\xef\xbb\xbfcaf\xc3\xa9", strict=True) == (
        "café"
    )
    assert formats_text_decode(b"caf\xe9 \x80", strict=True) == "café €"
    assert formats_text_decode("text", strict=True) == "text"


def test_strict_refuses_binary() -> None:
    """NUL bytes mean a binary file (an xlsx sent as csv)."""
    with pytest.raises(TextDecodeError) as caught:
        formats_text_decode(b"PK\x03\x04\x00\x00binary", strict=True)
    assert caught.value.reason == "binary"
    assert isinstance(caught.value, ValueError)
    assert formats_text_decode(b"a\x00b") == "a\x00b"


def test_strict_refuses_bad_utf16() -> None:
    """A UTF-16 mark with an odd trailing byte is not valid UTF-16."""
    with pytest.raises(TextDecodeError) as caught:
        formats_text_decode(codecs.BOM_UTF16_LE + b"a\x00b", strict=True)
    assert caught.value.reason == "utf16"
    assert formats_text_decode(codecs.BOM_UTF16_LE + b"a\x00b") == "a\ufffd"


def test_strict_refuses_unknown_encoding() -> None:
    """Bytes none of the encodings fits are refused, not replaced."""
    with pytest.raises(TextDecodeError, match="utf-8-sig, cp1252") as caught:
        formats_text_decode(b"\x81\xff", strict=True)
    assert caught.value.reason == "encoding"
    with pytest.raises(TextDecodeError):
        formats_text_decode(b"caf\xe9", encodings=("utf-8",), strict=True)
    assert (
        formats_text_decode(b"caf\xe9", encodings=("latin-1",), strict=True)
        == "café"
    )


def test_max_size() -> None:
    """Over max_size raises, strict or not; at the limit passes."""
    assert formats_text_decode(b"abcd", max_size=4) == "abcd"
    for strict in (False, True):
        with pytest.raises(TextDecodeError) as caught:
            formats_text_decode(b"abcde", max_size=4, strict=strict)
        assert caught.value.reason == "too_large"
