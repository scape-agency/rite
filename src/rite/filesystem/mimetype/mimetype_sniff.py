# =============================================================================
# Docstring
# =============================================================================

"""
Mimetype Sniff Module
=====================

Detect a MIME type from the content of a file, never from its name.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re

# =============================================================================
# Constants
# =============================================================================

_ICO = "image/vnd.microsoft.icon"

_SIGNATURES: tuple[tuple[bytes, str], ...] = (
    (b"\x89PNG\r\n\x1a\n", "image/png"),
    (b"\xff\xd8\xff", "image/jpeg"),
    (b"GIF87a", "image/gif"),
    (b"GIF89a", "image/gif"),
    (b"II*\x00", "image/tiff"),
    (b"MM\x00*", "image/tiff"),
    (b"\x00\x00\x01\x00", _ICO),
    (b"8BPS", "image/vnd.adobe.photoshop"),
    (b"\xff\x0a", "image/jxl"),
    (b"\x00\x00\x00\x0cJXL \r\n\x87\n", "image/jxl"),
    (b"%!PS-Adobe", "application/postscript"),
    (b"\xc5\xd0\xd3\xc6", "application/postscript"),
    (b"wOF2", "font/woff2"),
    (b"wOFF", "font/woff"),
    (b"OTTO", "font/otf"),
    (b"\x00\x01\x00\x00\x00", "font/ttf"),
    (b"true\x00", "font/ttf"),
    (b"ttcf", "font/collection"),
    (b"PK\x03\x04", "application/zip"),
    (b"PK\x05\x06", "application/zip"),
    (b"\x1f\x8b\x08", "application/gzip"),
    (b"BZh", "application/x-bzip2"),
    (b"\xfd7zXZ\x00", "application/x-xz"),
    (b"7z\xbc\xaf\x27\x1c", "application/x-7z-compressed"),
    (b"(\xb5/\xfd", "application/zstd"),
    (b"fLaC", "audio/flac"),
    (b"MThd", "audio/midi"),
    (b"SQLite format 3\x00", "application/vnd.sqlite3"),
    (b"\x00asm", "application/wasm"),
)

_EXECUTABLES: tuple[tuple[bytes, str], ...] = (
    (b"MZ", "application/vnd.microsoft.portable-executable"),
    (b"\x7fELF", "application/x-elf"),
    (b"\xfe\xed\xfa\xce", "application/x-mach-binary"),
    (b"\xfe\xed\xfa\xcf", "application/x-mach-binary"),
    (b"\xce\xfa\xed\xfe", "application/x-mach-binary"),
    (b"\xcf\xfa\xed\xfe", "application/x-mach-binary"),
    (b"\xca\xfe\xba\xbe", "application/x-mach-binary"),
    (b"#!", "text/x-shellscript"),
)

#: HEIF ``ftyp`` brands and the MIME type each one names.
HEIF_BRANDS: dict[bytes, str] = {
    b"heic": "image/heic",
    b"heix": "image/heic",
    b"heim": "image/heic",
    b"heis": "image/heic",
    b"hevc": "image/heic-sequence",
    b"hevx": "image/heic-sequence",
    b"hevm": "image/heic-sequence",
    b"hevs": "image/heic-sequence",
    b"avif": "image/avif",
    b"avis": "image/avif",
    b"mif1": "image/heif",
    b"mif2": "image/heif",
    b"msf1": "image/heif-sequence",
}
_GENERIC_HEIF = frozenset({b"mif1", b"mif2", b"msf1"})
_MOV_BRANDS = frozenset({b"qt  "})
_M4A_BRANDS = frozenset({b"M4A ", b"M4B ", b"M4P ", b"F4A ", b"F4B "})
_MP4_BRANDS = frozenset(
    {
        b"isom", b"iso2", b"iso3", b"iso4", b"iso5", b"iso6", b"iso7",
        b"iso8", b"iso9", b"mp41", b"mp42", b"mp71", b"avc1", b"M4V ",
        b"M4VH", b"M4VP", b"dash", b"mmp4", b"f4v ", b"MSNV", b"NDAS",
        b"XAVC", b"CAEP", b"ndxh",
    }
)  # fmt: skip
_MOV_ATOMS = frozenset({b"moov", b"mdat", b"wide", b"pnot"})

_MP3_RATES_V1 = (
    0,
    32,
    40,
    48,
    56,
    64,
    80,
    96,
    112,
    128,
    160,
    192,
    224,
    256,
    320,
)
_MP3_RATES_V2 = (0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160)
_MP3_SAMPLE_RATES = {
    3: (44100, 48000, 32000),
    2: (22050, 24000, 16000),
    0: (11025, 12000, 8000),
}

_HTML = re.compile(
    rb"<!doctype\s+html|<html[\s>]|<head[\s>]|<script[\s>]|<body[\s>]"
    rb"|<iframe[\s>]",
    re.IGNORECASE,
)
_HTML_ROOT = re.compile(rb"<!doctype\s+html|<html[\s>]", re.IGNORECASE)
_SVG = re.compile(rb"<(?:[\w.-]+:)?svg[\s>/]", re.IGNORECASE)

# =============================================================================
# Helper Functions
# =============================================================================


def _iso_bmff(data: bytes) -> str | None:
    """Return the type of an ISO base media file (``ftyp`` brands)."""
    if data[4:8] != b"ftyp":
        return "video/quicktime" if data[4:8] in _MOV_ATOMS else None
    size = int.from_bytes(data[0:4], "big")
    major = data[8:12]
    end = min(max(size, 16), len(data), 256)
    brands = [major] + [data[i : i + 4] for i in range(16, end - 3, 4)]
    if major in HEIF_BRANDS:
        generic = None
        for brand in brands:
            mime = HEIF_BRANDS.get(brand)
            if mime is not None and brand not in _GENERIC_HEIF:
                return mime
            generic = generic or mime
        return generic
    if major in _MOV_BRANDS:
        return "video/quicktime"
    if major in _M4A_BRANDS:
        return "audio/mp4"
    if major.startswith(b"3g2"):
        return "video/3gpp2"
    if major.startswith(b"3gp"):
        return "video/3gpp"
    if any(brand in _MP4_BRANDS for brand in brands):
        return "video/mp4"
    if any(brand in _MOV_BRANDS for brand in brands):
        return "video/quicktime"
    for brand in brands:
        if brand in HEIF_BRANDS:
            return HEIF_BRANDS[brand]
    return None


def _ebml(data: bytes) -> str | None:
    """Return the type of a Matroska/WebM file from its DocType."""
    index = data.find(b"\x42\x82", 4, 64)
    if index < 0 or index + 2 >= len(data):
        return None
    size = data[index + 2] & 0x7F
    doctype = data[index + 3 : index + 3 + size]
    if doctype == b"webm":
        return "video/webm"
    if doctype == b"matroska":
        return "video/x-matroska"
    return None


def _riff(data: bytes) -> str | None:
    """Return the type of a RIFF container (WebP, WAV, AVI)."""
    kind = data[8:12]
    if kind == b"WEBP":
        return "image/webp"
    if kind == b"WAVE":
        return "audio/wav"
    if kind == b"AVI ":
        return "video/x-msvideo"
    return None


def _ogg(data: bytes) -> str:
    """Return the type of an Ogg stream from its first codec header."""
    if b"\x80theora" in data[:4096]:
        return "video/ogg"
    if b"OpusHead" in data[:4096] or b"\x01vorbis" in data[:4096]:
        return "audio/ogg"
    return "application/ogg"


def _mp3_frame(data: bytes, offset: int) -> tuple[int, int] | None:
    """Return (version bits, frame length) of an MP3 frame, or None."""
    if (
        offset + 4 > len(data)
        or data[offset] != 0xFF
        or data[offset + 1] & 0xE0 != 0xE0
    ):
        return None
    version = (data[offset + 1] >> 3) & 0x03
    layer = (data[offset + 1] >> 1) & 0x03
    rate_index = data[offset + 2] >> 4
    sample_index = (data[offset + 2] >> 2) & 0x03
    if (
        version == 1
        or layer != 1
        or rate_index in (0, 15)
        or sample_index == 3
    ):
        return None
    rates = _MP3_RATES_V1 if version == 3 else _MP3_RATES_V2
    bitrate = rates[rate_index] * 1000
    sample_rate = _MP3_SAMPLE_RATES[version][sample_index]
    padding = (data[offset + 2] >> 1) & 0x01
    length = (144 if version == 3 else 72) * bitrate // sample_rate + padding
    return version, length


def _is_mp3(data: bytes) -> bool:
    """Return whether ``data`` starts with an ID3v2 tag or two MP3 frames."""
    if data.startswith(b"ID3") and len(data) > 10 and data[3] in (2, 3, 4):
        return True
    first = _mp3_frame(data, 0)
    if first is None:
        return False
    second = _mp3_frame(data, first[1])
    return second is not None and second[0] == first[0]


def _markup(data: bytes) -> str | None:
    """Return the type of UTF-8 markup (SVG, HTML, XML), else None."""
    if b"\x00" in data:
        return None
    try:
        data.decode("utf-8")
    except UnicodeDecodeError as error:
        if error.start < len(data) - 4:
            return None
    text = data.lstrip(b"\xef\xbb\xbf \t\r\n\f")
    if not text.startswith(b"<"):
        return None
    if _SVG.search(text) and not _HTML_ROOT.search(text):
        return "image/svg+xml"
    if _HTML.search(text):
        return "text/html"
    if text.startswith(b"<?xml"):
        return "application/xml"
    return None


def _signature(data: bytes) -> tuple[bool, str | None]:
    """Return ``(True, type)`` when a fixed signature matches ``data``."""
    for signature, mime in _SIGNATURES:
        if data.startswith(signature):
            # An ISO box of exactly 256 bytes starts with the ICO header
            # bytes (size 00 00 01 00): its ftyp/atom at offset 4 wins.
            if mime == _ICO and len(data) >= 12:
                iso = _iso_bmff(data)
                if iso is not None or data[4:8] == b"ftyp":
                    return True, iso
            return True, mime
    return False, None


# =============================================================================
# Functions
# =============================================================================


def mimetype_sniff(
    buf: bytes | bytearray | memoryview | None,
    *,
    max_probe: int = 8192,
) -> str | None:
    r"""
    Detect a MIME type from magic numbers and markup, or return ``None``.

    Only the content counts. Recognised: images (PNG, JPEG, GIF, WebP,
    TIFF, BMP, ICO, PSD, JPEG XL, SVG, HEIC/HEIF/AVIF by their ``ftyp``
    brands, a coded brand winning over the generic ``mif1``), PDF and
    PostScript, fonts (WOFF2, WOFF, OTF, TTF, TTC), archives (ZIP, GZIP,
    BZIP2, XZ, 7z, Zstandard), audio (MP3 by an ID3 tag or two valid
    consecutive frames, FLAC, WAV, M4A, Ogg, MIDI), video (MP4, QuickTime,
    3GPP, WebM, Matroska, AVI, Ogg Theora), SQLite, WebAssembly,
    executables (PE, ELF, Mach-O, ``#!`` scripts), HTML and XML.
    Anything else, plain text included, gives ``None``.

    Args:
        buf: The leading bytes of the file (a few KB is enough).
        max_probe: Bytes inspected at most.

    Returns:
        The MIME type, or ``None`` when unrecognised.

    Example:
        >>> mimetype_sniff(b"\x89PNG\r\n\x1a\n" + b"\x00" * 8)
        'image/png'
        >>> mimetype_sniff(b"\xff\xe0 not an mp3") is None
        True

    """
    if not buf:
        return None
    data = bytes(memoryview(buf)[:max_probe])

    matched, mime = _signature(data)
    if matched:
        return mime
    if b"%PDF-" in data[:1024]:
        return "application/pdf"
    if data[:4] == b"RIFF" and len(data) >= 12:
        riff = _riff(data)
        if riff is not None:
            return riff
    if (
        data.startswith(b"BM")
        and len(data) >= 14
        and data[6:10] == b"\x00\x00\x00\x00"
    ):
        return "image/bmp"
    if len(data) >= 12:
        iso = _iso_bmff(data)
        if iso is not None:
            return iso
    if data.startswith(b"\x1a\x45\xdf\xa3"):
        return _ebml(data)
    if data.startswith(b"OggS"):
        return _ogg(data)
    if _is_mp3(data):
        return "audio/mpeg"
    for signature, mime in _EXECUTABLES:
        if data.startswith(signature):
            return mime
    return _markup(data)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "HEIF_BRANDS",
    "mimetype_sniff",
]
