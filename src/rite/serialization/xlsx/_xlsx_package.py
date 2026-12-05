# =============================================================================
# Docstring
# =============================================================================

"""
Xlsx Package Module
===================

Private helpers of the ``.xlsx`` reader: open the package within limits,
read and parse its XML parts safely, find the sheets, the shared strings
and the date formats.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from dataclasses import dataclass
from datetime import datetime, time, timedelta
import functools
import io
import os
import posixpath
import re
from typing import IO, TypeAlias, Union
import xml.etree.ElementTree as ET  # nosec B405  # DTDs refused
import zipfile
import zlib

# Import | Local Modules
from rite.filesystem.compress.zip_read_member import zip_read_member
from rite.markup.xml.xml_parse_safe import XML_DECLARATIONS, xml_parse_safe

# Import | Local Modules
from .xlsx_error import XlsxError

# =============================================================================
# Types
# =============================================================================

#: A workbook: a path, its bytes, or a binary file opened for reading.
XlsxSource: TypeAlias = Union[
    str, os.PathLike[str], bytes, bytearray, memoryview, IO[bytes]
]

# =============================================================================
# Constants
# =============================================================================

#: The largest XML part read by default (64 MiB unpacked).
DEFAULT_MAX_PART_SIZE: int = 64 * 1024 * 1024

#: The largest unpacked workbook accepted by default (256 MiB).
DEFAULT_MAX_UNPACKED_SIZE: int = 256 * 1024 * 1024

#: The number of rows a worksheet can have.
XLSX_MAX_ROWS: int = 1_048_576

_WORKBOOK = "xl/workbook.xml"

_READ_ERRORS: tuple[type[BaseException], ...] = (
    zipfile.BadZipFile,
    OSError,
    NotImplementedError,
    RuntimeError,
    EOFError,
    zlib.error,
)

_XML_DECL = re.compile(r"^\s*<\?xml[^>]*\?>")

#: Built-in number formats that show a date or a time (ECMA-376 18.8.30;
#: 27-36 and 50-58 are the East Asian date formats).
_DATE_FORMAT_IDS = frozenset(
    {*range(14, 23), *range(27, 37), 45, 47, *range(50, 59)}
)

#: Built-in number formats that show elapsed time (``[h]:mm:ss``).
_ELAPSED_FORMAT_IDS = frozenset({46})

#: Parts of a format code that are no date or time tokens: quoted text,
#: escaped characters, padding, fills and bracketed sections.
_FORMAT_NOISE = re.compile(r'"[^"]*"|\\.|_.|\*.|\[[^\]]*\]')

_ELAPSED = re.compile(r"\[(?:h+|m+|s+)\]", re.IGNORECASE)

_DATE_TOKEN = re.compile(r"[dmyhs]", re.IGNORECASE)

_WINDOWS_EPOCH = datetime(1899, 12, 30)

_MAC_EPOCH = datetime(1904, 1, 1)

_MS_PER_DAY = 86_400_000

# =============================================================================
# Classes
# =============================================================================


@dataclass(frozen=True)
class _Sheet:
    """A sheet of the workbook: its name, part and whether it has cells."""

    name: str
    path: str
    worksheet: bool


# =============================================================================
# Functions
# =============================================================================


@functools.lru_cache(maxsize=512)
def local_name(tag: str) -> str:
    """Return an element tag without its namespace."""
    return tag.rsplit("}", 1)[-1]


def open_package(
    source: XlsxSource,
    max_unpacked_size: int | None,
) -> zipfile.ZipFile:
    """Open the zip package and check its unpacked size."""
    if isinstance(source, (bytes, bytearray, memoryview)):
        source = io.BytesIO(bytes(source))
    try:
        # The caller closes it (``with open_package(...)``).
        archive = zipfile.ZipFile(source)  # pylint: disable=R1732
    except (zipfile.BadZipFile, OSError, ValueError) as error:
        raise XlsxError("not an .xlsx workbook", "not_xlsx") from error
    if max_unpacked_size is not None:
        unpacked = sum(info.file_size for info in archive.infolist())
        if unpacked > max_unpacked_size:
            archive.close()
            raise XlsxError(
                f"workbook is too large when unpacked ({unpacked} bytes, "
                f"limit {max_unpacked_size})",
                "unpacked_too_large",
            )
    return archive


def read_part(archive: zipfile.ZipFile, name: str, max_size: int) -> bytes:
    """Return the bytes of one part, within ``max_size``."""
    try:
        info = archive.getinfo(name)
    except KeyError as error:
        raise XlsxError(f"missing part {name}", "missing_part") from error
    if info.is_dir():
        raise XlsxError(f"missing part {name}", "missing_part")
    if info.file_size > max_size:
        raise XlsxError(
            f"part {name} is too large (limit {max_size} bytes)", "too_large"
        )
    try:
        data = zip_read_member(archive, name, max_size=max_size, strict=True)
    except ValueError as error:
        raise XlsxError(
            f"part {name} is too large (limit {max_size} bytes)", "too_large"
        ) from error
    except _READ_ERRORS as error:
        raise XlsxError(f"part {name} is unreadable", "unreadable") from error
    return data or b""


def parse_part(
    archive: zipfile.ZipFile, name: str, max_size: int
) -> ET.Element:
    """Parse one XML part into its root element (no DTD, bounded)."""
    # Decoding and the DTD check first, so each refusal has its reason.
    text = part_text(name, read_part(archive, name, max_size))
    try:
        return xml_parse_safe(text, max_bytes=max_size)
    except ValueError as error:
        raise XlsxError(f"part {name}: {error}", "bad_xml") from error


def part_text(name: str, data: bytes) -> str:
    """Return a part as XML text without DTDs or an XML declaration."""
    try:
        if data.startswith((b"\xff\xfe", b"\xfe\xff")):
            text = data.decode("utf-16")
        else:
            text = data.decode("utf-8-sig")
    except UnicodeDecodeError as error:
        raise XlsxError(
            f"part {name}: XML is not UTF-8 or UTF-16", "encoding"
        ) from error
    text = text.lstrip(chr(0xFEFF))
    if XML_DECLARATIONS.search(text):
        raise XlsxError(
            f"part {name}: DTD and entity declarations are not allowed",
            "dtd",
        )
    return _XML_DECL.sub("", text, count=1)


def _resolve(base: str, target: str) -> str:
    """Return the part path a relationship target names."""
    if target.startswith("/"):
        return target.lstrip("/")
    return posixpath.normpath(posixpath.join(posixpath.dirname(base), target))


def _rels_path(part: str) -> str:
    """Return the path of a part's relationships."""
    folder, file = posixpath.split(part)
    return posixpath.join(folder, "_rels", f"{file}.rels")


def _relationships(
    archive: zipfile.ZipFile, part: str, max_size: int
) -> list[tuple[str, str, str]]:
    """Return ``(id, type, path)`` of each relationship of ``part``."""
    root = parse_part(archive, _rels_path(part), max_size)
    return [
        (
            rel.get("Id", ""),
            rel.get("Type", ""),
            _resolve(part, rel.get("Target", "")),
        )
        for rel in root.iter()
        if local_name(rel.tag) == "Relationship"
    ]


def workbook_path(archive: zipfile.ZipFile, max_size: int) -> str:
    """Return the path of the workbook part (``xl/workbook.xml``)."""
    if "_rels/.rels" in archive.namelist():
        for _, kind, path in _relationships(archive, "", max_size):
            if kind.endswith("/officeDocument"):
                return path
    return _WORKBOOK


def _relationship_id(element: ET.Element) -> str:
    """Return the ``r:id`` attribute of an element (any namespace)."""
    for key, value in element.attrib.items():
        if key.startswith("{") and local_name(key) == "id":
            return value
    return ""


@dataclass(frozen=True)
class Workbook:
    """What the reader needs from the workbook part and its relations."""

    sheets: tuple[_Sheet, ...]
    date1904: bool
    shared_strings: str | None
    styles: str | None


def read_workbook(archive: zipfile.ZipFile, max_size: int) -> Workbook:
    """Read the sheets, the date system and the part paths."""
    path = workbook_path(archive, max_size)
    root = parse_part(archive, path, max_size)
    relations = _relationships(archive, path, max_size)
    targets = {rid: (kind, target) for rid, kind, target in relations}
    sheets: list[_Sheet] = []
    date1904 = False
    for element in root.iter():
        name = local_name(element.tag)
        if name == "workbookPr":
            date1904 = element.get("date1904", "").lower() in ("1", "true")
        elif name == "sheet":
            kind, target = targets.get(_relationship_id(element), ("", ""))
            sheets.append(
                _Sheet(
                    element.get("name", ""),
                    target,
                    not kind.endswith("/chartsheet"),
                )
            )

    def find(suffix: str, fallback: str) -> str | None:
        for _, kind, target in relations:
            if kind.endswith(suffix):
                return target
        return fallback if fallback in archive.namelist() else None

    return Workbook(
        tuple(sheets),
        date1904,
        find("/sharedStrings", "xl/sharedStrings.xml"),
        find("/styles", "xl/styles.xml"),
    )


def element_text(element: ET.Element) -> str:
    """Return the text of the ``<t>`` runs under ``element``.

    Rich text runs are joined; phonetic runs (``<rPh>``) are left out.
    """
    parts: list[str] = []
    stack = [element]
    while stack:
        node = stack.pop()
        if node is not element:
            name = local_name(node.tag)
            if name == "rPh":
                continue
            if name == "t":
                parts.append(node.text or "")
                continue
        stack.extend(reversed(list(node)))
    return "".join(parts)


def read_shared_strings(
    archive: zipfile.ZipFile, path: str | None, max_size: int
) -> list[str]:
    """Return the shared string table (empty when there is none)."""
    if path is None:
        return []
    root = parse_part(archive, path, max_size)
    return [
        element_text(item)
        for item in root.iter()
        if local_name(item.tag) == "si"
    ]


def format_kind(format_id: int, code: str | None) -> str | None:
    """Return ``"date"``, ``"elapsed"`` or ``None`` for a number format."""
    if code is None:
        if format_id in _ELAPSED_FORMAT_IDS:
            return "elapsed"
        return "date" if format_id in _DATE_FORMAT_IDS else None
    first = code.split(";", 1)[0]
    if _ELAPSED.search(first):
        return "elapsed"
    return "date" if _DATE_TOKEN.search(_FORMAT_NOISE.sub("", first)) else None


def read_date_styles(
    archive: zipfile.ZipFile, path: str | None, max_size: int
) -> dict[int, str]:
    """Return the cell style indexes that show dates or elapsed time."""
    if path is None:
        return {}
    root = parse_part(archive, path, max_size)
    codes: dict[int, str] = {}
    kinds: dict[int, str] = {}
    for element in root.iter():
        if local_name(element.tag) == "numFmt":
            try:
                codes[int(element.get("numFmtId", ""))] = element.get(
                    "formatCode", ""
                )
            except ValueError:
                continue
    for element in root.iter():
        if local_name(element.tag) != "cellXfs":
            continue
        xfs = [x for x in element if local_name(x.tag) == "xf"]
        for index, xf in enumerate(xfs):
            try:
                format_id = int(xf.get("numFmtId", "0"))
            except ValueError:
                continue
            kind = format_kind(format_id, codes.get(format_id))
            if kind is not None:
                kinds[index] = kind
        break
    return kinds


def serial_to_datetime(
    value: float, kind: str, date1904: bool
) -> datetime | time | timedelta:
    """Return a date serial as a datetime, a time or a timedelta.

    As Excel shows it: a serial below 1 is a time of day; the 1900 date
    system counts the 29 February 1900 that never was.
    """
    if kind == "elapsed":
        return timedelta(milliseconds=round(value * _MS_PER_DAY))
    day, fraction = divmod(value, 1)
    diff = timedelta(milliseconds=round(fraction * _MS_PER_DAY))
    if 0 <= value < 1 and diff.days == 0:
        hours, rest = divmod(diff.seconds, 3600)
        minutes, seconds = divmod(rest, 60)
        return time(hours, minutes, seconds, diff.microseconds)
    if date1904:
        return _MAC_EPOCH + timedelta(days=day) + diff
    if 0 < value < 60:
        day += 1
    return _WINDOWS_EPOCH + timedelta(days=day) + diff


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "DEFAULT_MAX_PART_SIZE",
    "DEFAULT_MAX_UNPACKED_SIZE",
    "XLSX_MAX_ROWS",
    "Workbook",
    "XlsxSource",
    "element_text",
    "format_kind",
    "local_name",
    "open_package",
    "parse_part",
    "part_text",
    "read_date_styles",
    "read_part",
    "read_shared_strings",
    "read_workbook",
    "serial_to_datetime",
]
