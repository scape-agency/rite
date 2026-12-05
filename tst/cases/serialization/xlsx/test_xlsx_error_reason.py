# =============================================================================
# Test: XlsxError.reason
# =============================================================================

"""
Tests for the ``reason`` of rite.serialization.xlsx.XlsxError: every
refusal of the reader says why, beside its unchanged message.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable
import io
import zipfile

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.xlsx import (
    _xlsx_package,
    xlsx_column_index,
    xlsx_column_letter,
    xlsx_read_rows,
    xlsx_sheet_names,
    XlsxError,
)

# =============================================================================
# Helpers
# =============================================================================

MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG = "http://schemas.openxmlformats.org/package/2006/relationships"


def book(name: str, content: bytes | str) -> bytes:
    """A package with a single part."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(name, content)
    return buffer.getvalue()


def workbook(sheet_part: str | bytes) -> bytes:
    """A one-sheet workbook with the given sheet part."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr(
            "xl/workbook.xml",
            f'<workbook xmlns="{MAIN}" xmlns:r="{REL}"><sheets>'
            '<sheet name="S" sheetId="1" r:id="rId1"/></sheets></workbook>',
        )
        archive.writestr(
            "xl/_rels/workbook.xml.rels",
            f'<Relationships xmlns="{PKG}"><Relationship Id="rId1" '
            f'Type="{REL}/worksheet" Target="worksheets/sheet1.xml"/>'
            "</Relationships>",
        )
        archive.writestr("xl/worksheets/sheet1.xml", sheet_part)
    return buffer.getvalue()


def sheet(rows: str) -> str:
    """A worksheet part holding the given rows."""
    return (
        f'<worksheet xmlns="{MAIN}"><sheetData>{rows}</sheetData></worksheet>'
    )


DTD = '<!DOCTYPE x [<!ENTITY a "b">]>'
LATIN1 = f'<worksheet xmlns="{MAIN}">\xff</worksheet>'.encode("latin-1")
ROW = '<row r="1"><c r="A1" t="inlineStr"><is><t>x</t></is></c></row>'

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("call", "reason", "message"),
    [
        (lambda: xlsx_sheet_names(b"plain text"), "not_xlsx", "not an"),
        (
            lambda: xlsx_read_rows(workbook(sheet(ROW)), max_unpacked_size=10),
            "unpacked_too_large",
            "too large when unpacked",
        ),
        (
            lambda: xlsx_sheet_names(book("other.xml", "<x/>")),
            "missing_part",
            "missing part",
        ),
        (
            lambda: xlsx_sheet_names(
                book("xl/workbook.xml", b" " * 2000), max_part_size=1000
            ),
            "too_large",
            "is too large",
        ),
        (
            lambda: xlsx_sheet_names(book("xl/workbook.xml", DTD + "<x/>")),
            "dtd",
            "DTD",
        ),
        (
            lambda: list(xlsx_read_rows(workbook(DTD + sheet(ROW)))),
            "dtd",
            "DTD",
        ),
        (
            lambda: xlsx_sheet_names(book("xl/workbook.xml", LATIN1)),
            "encoding",
            "not UTF-8 or UTF-16",
        ),
        (
            lambda: list(xlsx_read_rows(workbook(LATIN1))),
            "encoding",
            "not UTF-8 or UTF-16",
        ),
        (
            lambda: xlsx_sheet_names(book("xl/workbook.xml", "<x>")),
            "bad_xml",
            "unreadable XML",
        ),
        (
            lambda: list(xlsx_read_rows(workbook(sheet("<row><c>")))),
            "bad_xml",
            "unreadable XML",
        ),
        (
            lambda: xlsx_read_rows(workbook(sheet(ROW)), "Nope"),
            "no_sheet",
            "no sheet",
        ),
        (
            lambda: list(
                xlsx_read_rows(
                    workbook(sheet('<row><c t="s"><v>9</v></c></row>'))
                )
            ),
            "bad_reference",
            "shared string",
        ),
        (
            lambda: list(
                xlsx_read_rows(
                    workbook(sheet('<row><c r="1"><v>1</v></c></row>'))
                )
            ),
            "bad_reference",
            "cell reference",
        ),
        (
            lambda: list(
                xlsx_read_rows(workbook(sheet('<row r="2000000"/>')))
            ),
            "bad_reference",
            "row number",
        ),
        (lambda: xlsx_column_index("XFE1"), "bad_reference", "cell reference"),
        (
            lambda: xlsx_column_letter(-1),
            "bad_reference",
            "must not be negative",
        ),
    ],
)
def test_reason(call: Callable[[], object], reason: str, message: str) -> None:
    """Each refusal carries its reason and keeps its message."""
    with pytest.raises(XlsxError, match=message) as caught:
        call()
    assert caught.value.reason == reason


def test_unreadable_part(monkeypatch: pytest.MonkeyPatch) -> None:
    """A part the zip module cannot read is ``"unreadable"``."""

    def broken(*_args: object, **_kwargs: object) -> bytes:
        raise zipfile.BadZipFile("bad CRC")

    monkeypatch.setattr(_xlsx_package, "zip_read_member", broken)
    with pytest.raises(XlsxError, match="is unreadable") as caught:
        list(xlsx_read_rows(workbook(sheet(ROW))))
    assert caught.value.reason == "unreadable"


def test_part_inflating_past_limit(monkeypatch: pytest.MonkeyPatch) -> None:
    """A part that inflates past its limit is ``"too_large"``."""

    def too_large(*_args: object, **_kwargs: object) -> bytes:
        raise ValueError("exceeds")

    monkeypatch.setattr(_xlsx_package, "zip_read_member", too_large)
    with pytest.raises(XlsxError, match="is too large") as caught:
        list(xlsx_read_rows(workbook(sheet(ROW))))
    assert caught.value.reason == "too_large"


def test_direct_construction() -> None:
    """Without a reason the error is ``"invalid"``; still a ``ValueError``."""
    error = XlsxError("something is off")
    assert error.reason == "invalid"
    assert str(error) == "something is off"
    assert isinstance(error, ValueError)
    assert XlsxError("x", reason="no_sheet").reason == "no_sheet"
