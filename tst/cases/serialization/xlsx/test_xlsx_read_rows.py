# =============================================================================
# Test: xlsx reader
# =============================================================================

"""
Tests for rite.serialization.xlsx: xlsx_read_rows, xlsx_sheet_names and
xlsx_column_index, on workbooks written by hand (no openpyxl needed).
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, time, timedelta
from decimal import Decimal
import io
from pathlib import Path
import zipfile

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.xlsx import (
    xlsx_column_index,
    xlsx_read_rows,
    xlsx_sheet_names,
    XlsxError,
    XlsxFormula,
)

# =============================================================================
# Helpers
# =============================================================================

MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
TYPE = REL


def tiny_xlsx(
    rows: list[list[str]], sheet: str = "Totaal-RGS9.9-def"
) -> bytes:
    """A minimal workbook with inline strings, as Roland's tests build."""
    cells = []
    for r, row in enumerate(rows, start=1):
        cs = "".join(
            f'<c r="{chr(65 + c)}{r}" t="inlineStr"><is><t>{v}</t></is></c>'
            for c, v in enumerate(row)
            if v != ""
        )
        cells.append(f'<row r="{r}">{cs}</row>')
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr(
            "xl/workbook.xml",
            f'<workbook xmlns="{MAIN}" xmlns:r="{REL}"><sheets>'
            f'<sheet name="Recap" sheetId="1" r:id="rId1"/>'
            f'<sheet name="{sheet}" sheetId="2" r:id="rId2"/></sheets>'
            "</workbook>",
        )
        archive.writestr(
            "xl/_rels/workbook.xml.rels",
            f'<Relationships xmlns="{PKG}">'
            '<Relationship Id="rId1" Target="worksheets/sheet1.xml" Type="x"/>'
            '<Relationship Id="rId2" Target="/xl/worksheets/sheet2.xml" '
            'Type="x"/></Relationships>',
        )
        archive.writestr(
            "xl/worksheets/sheet1.xml",
            f'<worksheet xmlns="{MAIN}"><sheetData/></worksheet>',
        )
        archive.writestr(
            "xl/worksheets/sheet2.xml",
            f'<worksheet xmlns="{MAIN}"><sheetData>{"".join(cells)}'
            "</sheetData></worksheet>",
        )
    return buffer.getvalue()


def full_xlsx(sheet_xml: str, *, date1904: bool = False) -> bytes:
    """A workbook with package rels, shared strings and date styles."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(
            "_rels/.rels",
            f'<?xml version="1.0" encoding="UTF-8"?>'
            f'<Relationships xmlns="{PKG}"><Relationship Id="rId1" '
            f'Type="{TYPE}/officeDocument" Target="xl/workbook.xml"/>'
            "</Relationships>",
        )
        pr = '<workbookPr date1904="1"/>' if date1904 else ""
        archive.writestr(
            "xl/workbook.xml",
            f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<workbook xmlns="{MAIN}" xmlns:r="{REL}">{pr}<sheets>'
            f'<sheet name="Chart" sheetId="9" r:id="rId9"/>'
            f'<sheet name="Data" sheetId="1" r:id="rId1"/></sheets>'
            "</workbook>",
        )
        archive.writestr(
            "xl/_rels/workbook.xml.rels",
            f'<Relationships xmlns="{PKG}">'
            f'<Relationship Id="rId9" Type="{TYPE}/chartsheet" '
            'Target="chartsheets/sheet1.xml"/>'
            f'<Relationship Id="rId1" Type="{TYPE}/worksheet" '
            'Target="worksheets/sheet1.xml"/>'
            f'<Relationship Id="rId2" Type="{TYPE}/sharedStrings" '
            'Target="sharedStrings.xml"/>'
            f'<Relationship Id="rId3" Type="{TYPE}/styles" '
            'Target="styles.xml"/></Relationships>',
        )
        archive.writestr(
            "xl/sharedStrings.xml",
            f'<sst xmlns="{MAIN}"><si><t>Naam</t></si>'
            "<si><r><t>Drukkerij </t></r><r><t>Oost</t></r>"
            "<rPh><t>phonetic</t></rPh></si><si><t/></si></sst>",
        )
        archive.writestr(
            "xl/styles.xml",
            f'<styleSheet xmlns="{MAIN}"><numFmts count="2">'
            '<numFmt numFmtId="164" formatCode="dd\\-mm\\-yyyy"/>'
            '<numFmt numFmtId="165" formatCode="#,##0.00 &quot;d&quot;"/>'
            "</numFmts><cellXfs>"
            '<xf numFmtId="0"/><xf numFmtId="14"/><xf numFmtId="164"/>'
            '<xf numFmtId="165"/><xf numFmtId="20"/><xf numFmtId="46"/>'
            "</cellXfs></styleSheet>",
        )
        archive.writestr(
            "xl/chartsheets/sheet1.xml",
            f'<chartsheet xmlns="{MAIN}"/>',
        )
        archive.writestr(
            "xl/worksheets/sheet1.xml",
            f'<worksheet xmlns="{MAIN}"><sheetData>{sheet_xml}'
            "</sheetData></worksheet>",
        )
    return buffer.getvalue()


SHEET = (
    '<row r="1"><c r="A1" t="s"><v>0</v></c><c r="B1" t="inlineStr">'
    "<is><t>Bedrag</t></is></c></row>"
    '<row r="2"><c r="A2" t="s"><v>1</v></c><c r="B2"><v>12.5</v></c>'
    '<c r="C2" s="1"><v>46053</v></c><c r="D2" t="b"><v>1</v></c>'
    '<c r="E2"><f>B2*2</f><v>25</v></c><c r="F2" t="str"><f>A1</f>'
    "<v>Naam</v></c></row>"
    '<row r="4"><c r="B4"><v>0.1</v></c><c r="C4" s="2"><v>45000.5</v></c>'
    '<c r="D4" s="3"><v>7</v></c><c r="E4" s="4"><v>0.5625</v></c>'
    '<c r="F4" s="5"><v>1.25</v></c><c r="G4" t="e"><v>#N/A</v></c>'
    '<c r="H4" t="s"><v>2</v></c><c r="I4"/></row>'
    '<row r="5"><c r="A5"><v>1E-5</v></c><c r="C5" t="b"><v>0</v></c></row>'
)

# =============================================================================
# Test Functions
# =============================================================================


def test_tiny_workbook_raw_rows() -> None:
    """Inline strings, gaps filled with "", absolute and relative targets."""
    data = tiny_xlsx(
        [["RGS9.9"], ["Code", "", "Naam"], ["B", "", "", "BALANS"]]
    )
    assert xlsx_sheet_names(data) == ["Recap", "Totaal-RGS9.9-def"]
    assert list(xlsx_read_rows(data, "Recap")) == []
    assert list(xlsx_read_rows(data, "Totaal*")) == [
        ["RGS9.9"],
        ["Code", "", "Naam"],
        ["B", "", "", "BALANS"],
    ]
    assert list(xlsx_read_rows(data, 1)) == list(
        xlsx_read_rows(data, "Totaal-RGS9.9-def")
    )


def test_paths_and_files(tmp_path: Path) -> None:
    """A path, a PathLike and a binary file work as the bytes do."""
    path = tmp_path / "book.xlsx"
    path.write_bytes(tiny_xlsx([["a"]]))
    assert xlsx_sheet_names(str(path)) == xlsx_sheet_names(path)
    with path.open("rb") as handle:
        assert list(xlsx_read_rows(handle, 1)) == [["a"]]


def test_raw_values() -> None:
    """Stored text: numbers as written, booleans 1/0, cached results."""
    rows = list(xlsx_read_rows(full_xlsx(SHEET)))
    assert rows == [
        ["Naam", "Bedrag"],
        ["Drukkerij Oost", "12.5", "46053", "1", "25", "Naam"],
        [],
        ["", "0.1", "45000.5", "7", "0.5625", "1.25", "#N/A", "", ""],
        ["1E-5", "", "0"],
    ]


def test_typed_values() -> None:
    """Typed: int/Decimal, dates by style, bool, errors, None for empty."""
    rows = list(xlsx_read_rows(full_xlsx(SHEET), typed=True))
    assert rows[0] == ["Naam", "Bedrag"]
    assert rows[1] == [
        "Drukkerij Oost",
        Decimal("12.5"),
        datetime(2026, 1, 31),
        True,
        25,
        "Naam",
    ]
    assert rows[2] == []
    assert rows[3] == [
        None,
        Decimal("0.1"),
        datetime(2023, 3, 15, 12, 0),
        7,
        time(13, 30),
        timedelta(hours=30),
        "#N/A",
        "",
        None,
    ]
    assert rows[4] == [Decimal("0.00001"), None, False]


def test_date1904() -> None:
    """The 1904 date system shifts serials."""
    sheet = '<row r="1"><c r="A1" s="1"><v>0</v></c><c r="B1" s="1"><v>1</v></c></row>'
    assert list(
        xlsx_read_rows(full_xlsx(sheet, date1904=True), typed=True)
    ) == [[time(0, 0), datetime(1904, 1, 2)]]
    early = '<row r="1"><c r="A1" s="1"><v>59</v></c><c r="B1" s="1"><v>61</v></c></row>'
    assert list(xlsx_read_rows(full_xlsx(early), typed=True)) == [
        [datetime(1900, 2, 28), datetime(1900, 3, 1)]
    ]


def test_formulas() -> None:
    """With formulas a formula cell gives its formula and cached value."""
    rows = list(xlsx_read_rows(full_xlsx(SHEET), typed=True, formulas=True))
    assert rows[1][4] == XlsxFormula("=B2*2", 25)
    assert str(rows[1][5]) == "=A1"
    raw = list(xlsx_read_rows(full_xlsx(SHEET), formulas=True))
    assert raw[1][4] == XlsxFormula("=B2*2", "25")


def test_sheet_selection() -> None:
    """Index among worksheets (chart sheets left out), name, prefix."""
    data = full_xlsx(SHEET)
    assert xlsx_sheet_names(data) == ["Chart", "Data"]
    assert list(xlsx_read_rows(data, 0)) == list(xlsx_read_rows(data, "Data"))
    assert list(xlsx_read_rows(data, "Chart")) == []
    for missing in ("Nope", "Dat", 1, -1, "X*"):
        with pytest.raises(XlsxError, match="no sheet"):
            xlsx_read_rows(data, missing)


def test_limits() -> None:
    """max_rows counts filled rows; max_columns drops later cells."""
    data = full_xlsx(SHEET)
    assert len(list(xlsx_read_rows(data, max_rows=3))) == 3
    assert list(xlsx_read_rows(data, max_rows=0)) == []
    assert list(xlsx_read_rows(data, max_columns=2))[1] == [
        "Drukkerij Oost",
        "12.5",
    ]
    with pytest.raises(XlsxError, match="unpacked"):
        xlsx_read_rows(data, max_unpacked_size=100)
    with pytest.raises(XlsxError, match="too large"):
        xlsx_read_rows(data, max_part_size=100)


def test_refusals() -> None:
    """Not a zip, missing parts, DTDs, oversized parts, bad XML."""
    with pytest.raises(XlsxError, match="not an .xlsx"):
        xlsx_sheet_names(b"plain text")

    def book(name: str, content: bytes | str) -> bytes:
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
            archive.writestr(name, content)
        return buffer.getvalue()

    with pytest.raises(XlsxError, match="missing part"):
        xlsx_sheet_names(book("other.xml", "<x/>"))
    with pytest.raises(XlsxError, match="DTD"):
        xlsx_sheet_names(
            book(
                "xl/workbook.xml",
                '<?xml version="1.0"?><!DOCTYPE x [<!ENTITY a "b">]><x/>',
            )
        )
    with pytest.raises(XlsxError, match="too large"):
        xlsx_sheet_names(
            book("xl/workbook.xml", b" " * 2000), max_part_size=1000
        )


def test_bad_sheet_content() -> None:
    """Bad XML, shared string indexes, references and DTDs in the sheet."""
    with pytest.raises(XlsxError, match="unreadable XML"):
        list(xlsx_read_rows(full_xlsx("<row><c>")))
    with pytest.raises(XlsxError, match="shared string"):
        list(xlsx_read_rows(full_xlsx('<row><c t="s"><v>9</v></c></row>')))
    with pytest.raises(XlsxError, match="cell reference"):
        list(xlsx_read_rows(full_xlsx('<row><c r="1"><v>1</v></c></row>')))
    with pytest.raises(XlsxError, match="row number"):
        list(xlsx_read_rows(full_xlsx('<row r="2000000"/>')))


def test_missing_references() -> None:
    """Rows and cells without r follow the previous one."""
    sheet = (
        "<row><c><v>1</v></c><c><v>2</v></c></row><row><c><v>3</v></c></row>"
    )
    assert list(xlsx_read_rows(full_xlsx(sheet))) == [["1", "2"], ["3"]]


@pytest.mark.parametrize(
    "reference, expected",
    [
        ("A1", 0),
        ("Z9", 25),
        ("AA1", 26),
        ("AB7", 27),
        ("ab7", 27),
        ("$C$3", 2),
        ("XFD1048576", 16383),
        ("B", 1),
    ],
)
def test_column_index(reference: str, expected: int) -> None:
    """Letters to a zero-based column."""
    assert xlsx_column_index(reference) == expected


@pytest.mark.parametrize("reference", ["7", "", "XFE1", "AAAA1", "?"])
def test_column_index_refused(reference: str) -> None:
    """No column letters, or beyond XFD."""
    with pytest.raises(XlsxError):
        xlsx_column_index(reference)
