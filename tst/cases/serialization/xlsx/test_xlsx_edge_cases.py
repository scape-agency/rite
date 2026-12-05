# =============================================================================
# Test: xlsx reader edge cases
# =============================================================================

"""
Edge cases of the xlsx reader: package and part errors, encodings, styles
without formats, cell kinds and row shapes that the main tests leave out.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timedelta
import io
import xml.etree.ElementTree as ET  # nosec B405  # test data only
import zipfile

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.xlsx import _xlsx_package, xlsx_read_rows, XlsxError
from rite.serialization.xlsx.xlsx_read_rows import _Cells

# =============================================================================
# Helpers
# =============================================================================

MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG = "http://schemas.openxmlformats.org/package/2006/relationships"


def sheet(rows: str, wrap: bool = True) -> str:
    """A worksheet part; ``wrap`` puts the rows in ``<sheetData>``."""
    body = f"<sheetData>{rows}</sheetData>" if wrap else rows
    return f'<worksheet xmlns="{MAIN}">{body}</worksheet>'


def build(
    sheet_part: str | bytes = "",
    *,
    target: str = "worksheets/sheet1.xml",
    rid: str = 'r:id="rId1"',
    styles: str | None = None,
    root_rels: str | None = None,
    folders: tuple[str, ...] = (),
) -> bytes:
    """A one-sheet workbook with the given parts."""
    rels = (
        f'<Relationship Id="rId1" Type="{REL}/worksheet" '
        f'Target="{target}"/>'
    )
    if styles is not None:
        rels += (
            f'<Relationship Id="rId2" Type="{REL}/styles" '
            'Target="styles.xml"/>'
        )
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        if root_rels is not None:
            archive.writestr("_rels/.rels", root_rels)
        archive.writestr(
            "xl/workbook.xml",
            f'<workbook xmlns="{MAIN}" xmlns:r="{REL}"><sheets>'
            f'<sheet name="S" sheetId="1" {rid}/></sheets></workbook>',
        )
        archive.writestr(
            "xl/_rels/workbook.xml.rels",
            f'<Relationships xmlns="{PKG}">{rels}</Relationships>',
        )
        for folder in folders:
            archive.writestr(zipfile.ZipInfo(folder), b"")
        archive.writestr("xl/worksheets/sheet1.xml", sheet_part or sheet(""))
        if styles is not None:
            archive.writestr("xl/styles.xml", styles)
    return buffer.getvalue()


INLINE = '<row r="1"><c r="A1" t="inlineStr"><is><t>x</t></is></c></row>'

# =============================================================================
# Test Functions: package and parts
# =============================================================================


def test_no_unpacked_limit() -> None:
    """``max_unpacked_size=None`` skips the unpacked-size check."""
    data = build(sheet(INLINE))
    assert list(xlsx_read_rows(data, max_unpacked_size=None)) == [["x"]]


def test_folder_part_is_missing() -> None:
    """A relationship that names a folder entry is a missing part."""
    data = build(target="/xl/ws/", folders=("xl/ws/",))
    with pytest.raises(XlsxError, match="missing part xl/ws/"):
        list(xlsx_read_rows(data))


def test_sheet_without_relationship_id() -> None:
    """A sheet without ``r:id`` names no part."""
    with pytest.raises(XlsxError, match="missing part"):
        list(xlsx_read_rows(build(rid="")))


def test_member_larger_than_its_header(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A member that inflates past the limit is refused as too large."""

    def too_large(*_args: object, **_kwargs: object) -> bytes:
        raise ValueError("exceeds")

    monkeypatch.setattr(_xlsx_package, "zip_read_member", too_large)
    with pytest.raises(XlsxError, match="is too large"):
        list(xlsx_read_rows(build(sheet(INLINE))))


def test_member_unreadable(monkeypatch: pytest.MonkeyPatch) -> None:
    """A member the zip module cannot read is reported as unreadable."""

    def broken(*_args: object, **_kwargs: object) -> bytes:
        raise zipfile.BadZipFile("bad CRC")

    monkeypatch.setattr(_xlsx_package, "zip_read_member", broken)
    with pytest.raises(XlsxError, match="is unreadable"):
        list(xlsx_read_rows(build(sheet(INLINE))))


def test_utf16_sheet() -> None:
    """A sheet part in UTF-16 (with its BOM) is read."""
    data = build(sheet(INLINE).encode("utf-16"))
    assert list(xlsx_read_rows(data)) == [["x"]]


def test_sheet_not_utf8() -> None:
    """A sheet part that is neither UTF-8 nor UTF-16 is refused."""
    data = build(
        f'<worksheet xmlns="{MAIN}">\xff</worksheet>'.encode("latin-1")
    )
    with pytest.raises(XlsxError, match="not UTF-8 or UTF-16"):
        list(xlsx_read_rows(data))


def test_sheet_with_dtd() -> None:
    """A DTD in a sheet part is refused."""
    data = build('<!DOCTYPE w [<!ENTITY a "b">]>' + sheet(INLINE))
    with pytest.raises(XlsxError, match="DTD and entity declarations"):
        list(xlsx_read_rows(data))


def test_root_rels_without_office_document() -> None:
    """Package relationships without an office document fall back."""
    root = (
        f'<Relationships xmlns="{PKG}"><Relationship Id="rId1" '
        'Type="http://example.com/core-properties" Target="docProps/core.xml"/>'
        "</Relationships>"
    )
    assert list(xlsx_read_rows(build(sheet(INLINE), root_rels=root))) == [
        ["x"]
    ]


# =============================================================================
# Test Functions: styles
# =============================================================================


def test_styles_skip_bad_ids_and_find_elapsed_codes() -> None:
    """Bad format ids are skipped; a ``[h]`` code reads as elapsed time."""
    styles = (
        f'<styleSheet xmlns="{MAIN}"><numFmts>'
        '<numFmt numFmtId="x" formatCode="yyyy"/>'
        '<numFmt numFmtId="164" formatCode="[h]:mm"/></numFmts>'
        '<cellXfs><xf numFmtId="bad"/><xf numFmtId="164"/>'
        '<xf numFmtId="14"/></cellXfs></styleSheet>'
    )
    rows = (
        '<row r="1"><c r="A1" s="0"><v>3</v></c><c r="B1" s="1"><v>0.5</v>'
        '</c><c r="C1" s="2"><v>46053</v></c></row>'
    )
    data = build(sheet(rows), styles=styles)
    assert list(xlsx_read_rows(data, typed=True)) == [
        [3, timedelta(hours=12), datetime(2026, 1, 31)]
    ]


def test_styles_without_cell_formats() -> None:
    """A style sheet without ``<cellXfs>`` marks no cell as a date."""
    styles = f'<styleSheet xmlns="{MAIN}"><numFmts/></styleSheet>'
    data = build(
        sheet('<row r="1"><c r="A1" s="0"><v>7</v></c></row>'), styles=styles
    )
    assert list(xlsx_read_rows(data, typed=True)) == [[7]]


def test_typed_without_styles_part() -> None:
    """Typed reading works without a styles part."""
    data = build(sheet('<row r="1"><c r="A1" s="1"><v>46053</v></c></row>'))
    assert list(xlsx_read_rows(data, typed=True)) == [[46053]]


# =============================================================================
# Test Functions: cells and rows
# =============================================================================


def test_cell_kinds() -> None:
    """Other cell children, ISO date cells, text and overflowing serials."""
    styles = (
        f'<styleSheet xmlns="{MAIN}"><cellXfs><xf numFmtId="0"/>'
        '<xf numFmtId="14"/></cellXfs></styleSheet>'
    )
    rows = (
        '<row r="1"><c r="A1"><extLst/><v>1</v></c>'
        '<c r="B1" t="d"><v>2026-01-02T03:04:05</v></c>'
        '<c r="C1" t="d"><v>soon</v></c><c r="D1"><v>abc</v></c>'
        '<c r="E1" s="1"><v>99999999999</v></c></row>'
    )
    data = build(sheet(rows), styles=styles)
    assert list(xlsx_read_rows(data, typed=True)) == [
        [1, datetime(2026, 1, 2, 3, 4, 5), "soon", "abc", 99999999999]
    ]


def test_typed_empty_text_is_none() -> None:
    """An empty value text counts as an empty cell."""
    cells = _Cells([], {}, False, True, False)
    assert cells.value(ET.fromstring('<c r="A1"><v>1</v></c>')) == 1
    assert cells._typed("n", "", ET.Element("c")) is None


def test_row_shapes() -> None:
    """Other row children are skipped; an empty row gives ``[]``."""
    rows = (
        '<row r="1"><extLst/><c r="A1" t="inlineStr"><is><t>a</t></is></c>'
        '</row><row r="2"/>'
    )
    assert list(xlsx_read_rows(build(sheet(rows)))) == [["a"], []]


def test_max_rows_inside_a_gap() -> None:
    """``max_rows`` also stops inside a run of missing rows."""
    rows = INLINE + '<row r="5"><c r="A5"><v>5</v></c></row>'
    assert list(xlsx_read_rows(build(sheet(rows)), max_rows=2)) == [["x"], []]


def test_rows_outside_sheet_data() -> None:
    """Rows not wrapped in ``<sheetData>`` are still read."""
    assert list(xlsx_read_rows(build(sheet(INLINE, wrap=False)))) == [["x"]]


# =============================================================================
# Main
# =============================================================================

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
