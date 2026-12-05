# =============================================================================
# Test: mimetype_sniff
# =============================================================================

"""
Tests for rite.filesystem.mimetype.mimetype_sniff.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.mimetype.mimetype_sniff import HEIF_BRANDS, mimetype_sniff

# =============================================================================
# Helpers
# =============================================================================

#: A valid MPEG-1 layer III frame header: 128 kbit/s, 44.1 kHz (417 bytes).
_MP3_FRAME = b"\xff\xfb\x90\x00" + b"\x00" * 413


def _ftyp(major: bytes, *compatible: bytes) -> bytes:
    """Return an ``ftyp`` box with the given brands."""
    body = b"ftyp" + major + b"\x00\x00\x00\x00" + b"".join(compatible)
    return (len(body) + 4).to_bytes(4, "big") + body + b"\x00" * 16


# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("data", "expected"),
    [
        (b"\x89PNG\r\n\x1a\n\x00\x00", "image/png"),
        (b"\xff\xd8\xff\xe0\x00\x10JFIF", "image/jpeg"),
        (b"GIF87a....", "image/gif"),
        (b"GIF89a....", "image/gif"),
        (b"II*\x00\x08\x00", "image/tiff"),
        (b"MM\x00*\x00\x00", "image/tiff"),
        (b"\x00\x00\x01\x00\x01\x00", "image/vnd.microsoft.icon"),
        (b"8BPS\x00\x01", "image/vnd.adobe.photoshop"),
        (b"\xff\x0a\x00", "image/jxl"),
        (b"\x00\x00\x00\x0cJXL \r\n\x87\n", "image/jxl"),
        (b"BM\x36\x00\x00\x00\x00\x00\x00\x00\x36\x00\x00\x00", "image/bmp"),
        (b"RIFF\x00\x00\x00\x00WEBPVP8 ", "image/webp"),
        (b"RIFF\x00\x00\x00\x00WAVEfmt ", "audio/wav"),
        (b"RIFF\x00\x00\x00\x00AVI LIST", "video/x-msvideo"),
        (b"%PDF-1.7\n", "application/pdf"),
        (b"\n\n%PDF-1.4", "application/pdf"),
        (b"%!PS-Adobe-3.0 EPSF", "application/postscript"),
        (b"\xc5\xd0\xd3\xc6\x00", "application/postscript"),
        (b"wOF2\x00\x01", "font/woff2"),
        (b"wOFF\x00\x01", "font/woff"),
        (b"OTTO\x00\x0a", "font/otf"),
        (b"\x00\x01\x00\x00\x00\x0c", "font/ttf"),
        (b"true\x00\x0c", "font/ttf"),
        (b"ttcf\x00\x01", "font/collection"),
        (b"PK\x03\x04\x14\x00", "application/zip"),
        (b"PK\x05\x06\x00\x00", "application/zip"),
        (b"\x1f\x8b\x08\x00", "application/gzip"),
        (b"BZh91AY", "application/x-bzip2"),
        (b"\xfd7zXZ\x00\x00", "application/x-xz"),
        (b"7z\xbc\xaf\x27\x1c\x00", "application/x-7z-compressed"),
        (b"(\xb5/\xfd\x00", "application/zstd"),
        (b"fLaC\x00\x00\x00\x22", "audio/flac"),
        (b"MThd\x00\x00\x00\x06", "audio/midi"),
        (b"SQLite format 3\x00\x10", "application/vnd.sqlite3"),
        (b"\x00asm\x01\x00\x00\x00", "application/wasm"),
        (b"ID3\x04\x00\x00\x00\x00\x00\x00\x00", "audio/mpeg"),
        (_MP3_FRAME * 2, "audio/mpeg"),
        (b"OggS" + b"\x00" * 24 + b"\x80theora", "video/ogg"),
        (b"OggS" + b"\x00" * 24 + b"OpusHead", "audio/ogg"),
        (b"OggS" + b"\x00" * 24 + b"\x01vorbis", "audio/ogg"),
        (b"OggS\x00\x02", "application/ogg"),
        (b"MZ\x90\x00", "application/vnd.microsoft.portable-executable"),
        (b"\x7fELF\x02\x01", "application/x-elf"),
        (b"\xcf\xfa\xed\xfe\x07", "application/x-mach-binary"),
        (b"\xca\xfe\xba\xbe\x00", "application/x-mach-binary"),
        (b"#!/bin/sh\necho hi", "text/x-shellscript"),
    ],
)
def test_signatures(data: bytes, expected: str) -> None:
    """Magic numbers map to MIME types."""
    assert mimetype_sniff(data) == expected


@pytest.mark.parametrize(
    ("data", "expected"),
    [
        (_ftyp(b"isom", b"isom", b"avc1"), "video/mp4"),
        (_ftyp(b"XXXX", b"mp42"), "video/mp4"),
        (_ftyp(b"qt  "), "video/quicktime"),
        (_ftyp(b"XXXX", b"qt  "), "video/quicktime"),
        (b"\x00\x00\x00\x08moov" + b"\x00" * 8, "video/quicktime"),
        (_ftyp(b"M4A ", b"isom"), "audio/mp4"),
        (_ftyp(b"3gp5"), "video/3gpp"),
        (_ftyp(b"3g2a"), "video/3gpp2"),
        (_ftyp(b"heic", b"mif1", b"heic"), "image/heic"),
        (_ftyp(b"mif1", b"mif1", b"heic"), "image/heic"),
        (_ftyp(b"mif1", b"mif1", b"avif"), "image/avif"),
        (_ftyp(b"mif1", b"mif1"), "image/heif"),
        (_ftyp(b"mif2", b"mif2"), "image/heif"),
        (_ftyp(b"mif2", b"mif2", b"avif"), "image/avif"),
        (_ftyp(b"XXXX", b"mif2"), "image/heif"),
        (_ftyp(b"msf1", b"hevc"), "image/heic-sequence"),
        (_ftyp(b"avis"), "image/avif"),
        (_ftyp(b"XXXX", b"avif"), "image/avif"),
    ],
)
def test_iso_base_media(data: bytes, expected: str) -> None:
    """ftyp brands decide between video, audio and HEIF images."""
    assert mimetype_sniff(data) == expected


def test_unknown_iso_brand_is_none() -> None:
    """An unknown ftyp brand gives None (not octet-stream)."""
    assert mimetype_sniff(_ftyp(b"unko", b"zzzz")) is None


def test_heif_brands_table() -> None:
    """The HEIF brand table names the coded and generic brands."""
    assert HEIF_BRANDS[b"heic"] == "image/heic"
    assert HEIF_BRANDS[b"mif1"] == "image/heif"
    assert HEIF_BRANDS[b"mif2"] == "image/heif"


@pytest.mark.parametrize(
    ("doctype", "expected"),
    [(b"webm", "video/webm"), (b"matroska", "video/x-matroska")],
)
def test_ebml(doctype: bytes, expected: str) -> None:
    """The EBML DocType decides between WebM and Matroska."""
    data = (
        b"\x1a\x45\xdf\xa3\x9f\x42\x86\x81\x01\x42\x82"
        + bytes([0x80 | len(doctype)])
        + doctype
    )
    assert mimetype_sniff(data) == expected


def test_ebml_unknown_doctype() -> None:
    """Unknown or missing DocTypes give None."""
    assert mimetype_sniff(b"\x1a\x45\xdf\xa3\x42\x82\x83abc") is None
    assert mimetype_sniff(b"\x1a\x45\xdf\xa3\x00\x00\x00") is None
    assert mimetype_sniff(b"\x1a\x45\xdf\xa3\x00\x42\x82") is None


@pytest.mark.parametrize(
    "data",
    [
        b"\xff\xe0" + b"\x00" * 100,
        b"\xff\xfb\x90\x00" + b"\x00" * 10,
        _MP3_FRAME + b"\xff\xf3\x90\x00" + b"\x00" * 10,
        b"\xff\xfb\xf0\x00" + b"\x00" * 600,
        b"\xff\xfd\x90\x00" + b"\x00" * 600,
        b"\xff\xeb\x90\x00" + b"\x00" * 600,
        b"\xff\xfb\x9c\x00" + b"\x00" * 600,
        b"ID3\x09\x00\x00\x00\x00\x00\x00\x00",
        b"ID3\x04",
    ],
)
def test_mp3_false_positives(data: bytes) -> None:
    """Frame-sync bytes alone are not MP3."""
    assert mimetype_sniff(data) is None


def test_mp3_mpeg2_frames() -> None:
    """Two MPEG-2 layer III frames are MP3 too."""
    frame = b"\xff\xf3\x90\x00" + b"\x00" * 257  # 80 kbit/s, 22.05 kHz
    assert mimetype_sniff(frame * 2) == "audio/mpeg"


@pytest.mark.parametrize(
    ("data", "expected"),
    [
        (b'<svg xmlns="http://www.w3.org/2000/svg"></svg>', "image/svg+xml"),
        (b"\xef\xbb\xbf  <?xml version='1.0'?><svg/>", "image/svg+xml"),
        (b"<!-- c --><svg:svg xmlns:svg='x'>", "image/svg+xml"),
        (b"<!DOCTYPE html><html><svg></svg></html>", "text/html"),
        (b"<html><body>hi</body></html>", "text/html"),
        (b"  <script>alert(1)</script>", "text/html"),
        (b"<?xml version='1.0'?><root/>", "application/xml"),
        (b"<p>a paragraph</p>", None),
        (b"plain text", None),
        (b'{"json": true}', None),
        (b"<svg>\x00", None),
        (b"<svg>\xff\xfe" + b"x" * 10, None),
        ("<svg>é".encode()[:-1], "image/svg+xml"),
    ],
)
def test_markup(data: bytes, expected: str | None) -> None:
    """Markup is told apart; other text gives None."""
    assert mimetype_sniff(data) == expected


def test_edge_inputs() -> None:
    """Empty, None, short and buffer-type inputs."""
    assert mimetype_sniff(b"") is None
    assert mimetype_sniff(None) is None
    assert mimetype_sniff(b"\x00") is None
    assert mimetype_sniff(b"RIFF\x00\x00\x00\x00UNKN") is None
    assert mimetype_sniff(b"RIFF\x00\x00") is None
    assert mimetype_sniff(b"BM\x00\x00") is None
    assert mimetype_sniff(bytearray(b"GIF89a")) == "image/gif"
    assert mimetype_sniff(memoryview(b"GIF89a")) == "image/gif"


def test_max_probe() -> None:
    """Only max_probe bytes are inspected."""
    data = b"x" * 600 + b"%PDF-1.4"
    assert mimetype_sniff(data) == "application/pdf"
    assert mimetype_sniff(data, max_probe=512) is None


@pytest.mark.parametrize(
    ("box", "expected"),
    [
        (b"ftypheic", "image/heic"),
        (b"ftypisom", "video/mp4"),
        (b"ftypqt  ", "video/quicktime"),
        (b"moov\x00\x00\x00\x6c", "video/quicktime"),
        (b"ftypzzzz", None),
    ],
)
def test_256_byte_box_is_not_ico(box: bytes, expected: str | None) -> None:
    """A 256-byte ISO box (size 00 00 01 00) is not taken for an ICO."""
    data = (256).to_bytes(4, "big") + box + b"\x00" * 244
    assert mimetype_sniff(data) == expected


def test_ico_with_directory_entry() -> None:
    """A real ICO header with its first directory entry stays an ICO."""
    data = b"\x00\x00\x01\x00\x01\x00" + b"\x10\x10\x00\x00\x01\x00"
    assert mimetype_sniff(data + b"\x20\x00" * 4) == "image/vnd.microsoft.icon"
