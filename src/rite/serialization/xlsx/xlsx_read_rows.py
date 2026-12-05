# =============================================================================
# Docstring
# =============================================================================

"""
Xlsx Read Rows Module
=====================

Read the rows of one sheet of an ``.xlsx`` workbook with the standard
library only (zipfile and ElementTree), within size limits and without
DTDs: as the text stored in the file, or as typed values (numbers,
booleans, dates).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterator
from datetime import datetime
from decimal import Decimal
import functools
import math
from typing import Any, cast
import xml.etree.ElementTree as ET  # nosec B405  # DTDs refused

# Import | Local Modules
from ._xlsx_package import (
    DEFAULT_MAX_PART_SIZE,
    DEFAULT_MAX_UNPACKED_SIZE,
    element_text,
    local_name,
    open_package,
    part_text,
    read_date_styles,
    read_part,
    read_shared_strings,
    read_workbook,
    serial_to_datetime,
    Workbook,
    XLSX_MAX_ROWS,
    XlsxSource,
)
from .xlsx_column_index import xlsx_column_index, XLSX_MAX_COLUMNS
from .xlsx_error import XlsxError
from .xlsx_formula import XlsxFormula

# =============================================================================
# Constants
# =============================================================================

_CHUNK = 1024 * 1024

# =============================================================================
# Classes
# =============================================================================


class _Cells:
    """Turn ``<c>`` elements into values."""

    def __init__(
        self,
        strings: list[str],
        date_styles: dict[int, str],
        date1904: bool,
        typed: bool,
        formulas: bool,
    ) -> None:
        """Keep what the cells refer to."""
        self.strings = strings
        self.date_styles = date_styles
        self.date1904 = date1904
        self.typed = typed
        self.formulas = formulas

    def value(self, cell: ET.Element) -> Any:
        """Return the value of one cell."""
        value_element = formula = inline = None
        for child in cell:
            name = local_name(child.tag)
            if name == "v":
                value_element = child
            elif name == "f":
                formula = child
            elif name == "is":
                inline = child
        kind = cell.get("t", "n")
        if kind == "inlineStr":
            text: str | None = (
                element_text(inline) if inline is not None else ""
            )
        else:
            text = value_element.text if value_element is not None else None
        value = (
            self._typed(kind, text, cell)
            if self.typed
            else self._raw(kind, text)
        )
        if self.formulas and formula is not None:
            return XlsxFormula("=" + (formula.text or ""), value)
        return value

    def _shared(self, text: str) -> str:
        """Return a shared string by its index."""
        try:
            return self.strings[int(text)]
        except (ValueError, IndexError) as error:
            raise XlsxError(
                f"bad shared string index {text!r}", "bad_reference"
            ) from error

    def _raw(self, kind: str, text: str | None) -> str:
        """Return the text the file stores for a cell."""
        if not text:
            return ""
        return self._shared(text) if kind == "s" else text

    def _typed(self, kind: str, text: str | None, cell: ET.Element) -> Any:
        """Return a cell's value as Python type."""
        if kind == "inlineStr":
            return text
        if text is None:
            return None
        if kind == "str":
            return text
        if text == "":
            return None
        if kind == "s":
            return self._shared(text)
        if kind == "e":
            return text
        if kind == "b":
            return text.strip() not in ("0", "", "false")
        if kind == "d":
            try:
                return datetime.fromisoformat(text.strip())
            except ValueError:
                return text
        return self._number(text, cell)

    def _number(self, text: str, cell: ET.Element) -> Any:
        """Return a number cell: int, Decimal, or a date by its style."""
        try:
            number = float(text)
        except ValueError:
            return text
        style = cell.get("s")
        kind = (
            self.date_styles.get(int(style))
            if style and style.isdigit()
            else None
        )
        if kind is not None and math.isfinite(number):
            try:
                return serial_to_datetime(number, kind, self.date1904)
            except (OverflowError, ValueError):
                pass
        if not any(char in text for char in ".eE") and math.isfinite(number):
            # float() read it without a point or exponent, so int() can too.
            return int(text)
        return Decimal(repr(number))


# =============================================================================
# Functions
# =============================================================================


def _pick(workbook: Workbook, sheet: int | str) -> str:
    """Return the part path of the sheet asked for."""
    if isinstance(sheet, int):
        worksheets = [s for s in workbook.sheets if s.worksheet]
        if 0 <= sheet < len(worksheets):
            return worksheets[sheet].path
    else:
        prefix = sheet.endswith("*")
        wanted = sheet.removesuffix("*")
        for candidate in workbook.sheets:
            if (
                candidate.name.startswith(wanted)
                if prefix
                else candidate.name == wanted
            ):
                return candidate.path
    raise XlsxError(f"no sheet {sheet!r}", "no_sheet")


def _events(name: str, text: str) -> Iterator[tuple[str, ET.Element]]:
    """Yield the start and end events of a part, fed in chunks."""
    parser: ET.XMLPullParser[ET.Element] = ET.XMLPullParser(
        events=("start", "end")
    )
    try:
        for start in range(0, len(text), _CHUNK):
            parser.feed(text[start : start + _CHUNK])
            yield from cast(
                Iterator[tuple[str, ET.Element]], parser.read_events()
            )
        parser.close()
        yield from cast(Iterator[tuple[str, ET.Element]], parser.read_events())
    except ET.ParseError as error:
        raise XlsxError(
            f"part {name}: unreadable XML ({error})", "bad_xml"
        ) from error


def _rows(
    name: str,
    text: str,
    cells: _Cells,
    max_rows: int | None,
    max_columns: int,
) -> Iterator[list[Any]]:
    """Yield the rows of a sheet part, streaming."""
    empty: Any = None if cells.typed else ""
    sheet_data: ET.Element | None = None
    previous = 0
    yielded = 0
    for event, element in _events(name, text):
        tag = local_name(element.tag)
        if event == "start":
            if tag == "sheetData":
                sheet_data = element
            continue
        if tag != "row":
            continue
        number = _row_number(element, previous)
        while previous + 1 < number:
            if max_rows is not None and yielded >= max_rows:
                return
            yield []
            yielded += 1
            previous += 1
        if max_rows is not None and yielded >= max_rows:
            return
        yield _row(element, cells, max_columns, empty)
        yielded += 1
        previous = number
        if sheet_data is not None:
            sheet_data.remove(element)
        else:
            element.clear()


def _row_number(row: ET.Element, previous: int) -> int:
    """Return the 1-based number of a row (``r``, else the next one)."""
    try:
        number = int(row.get("r", ""))
    except ValueError:
        number = previous + 1
    number = max(number, previous + 1)
    if number > XLSX_MAX_ROWS:
        raise XlsxError(f"bad row number {number}", "bad_reference")
    return number


@functools.lru_cache(maxsize=1024)
def _letters_column(letters: str) -> int:
    """Return the column of a reference's letters (cached)."""
    return xlsx_column_index(letters)


def _column(reference: str) -> int:
    """Return the zero-based column of a cell reference."""
    letters = reference.rstrip("0123456789")
    if not letters or len(letters) > 4:
        return xlsx_column_index(reference)
    return _letters_column(letters)


def _row(
    row: ET.Element, cells: _Cells, max_columns: int, empty: Any
) -> list[Any]:
    """Return the values of one ``<row>``, gaps filled with ``empty``."""
    values: dict[int, Any] = {}
    column = -1
    for cell in row:
        if local_name(cell.tag) != "c":
            continue
        reference = cell.get("r")
        column = _column(reference) if reference else column + 1
        if column < max_columns:
            values[column] = cells.value(cell)
    if not values:
        return []
    return [values.get(i, empty) for i in range(max(values) + 1)]


def xlsx_read_rows(
    source: XlsxSource,
    sheet: int | str = 0,
    *,
    typed: bool = False,
    formulas: bool = False,
    max_rows: int | None = None,
    max_columns: int = XLSX_MAX_COLUMNS,
    max_part_size: int = DEFAULT_MAX_PART_SIZE,
    max_unpacked_size: int | None = DEFAULT_MAX_UNPACKED_SIZE,
) -> Iterator[list[Any]]:
    """
    Return an iterator over the rows of one sheet of a workbook.

    The package is opened and checked at once (limits, DTDs, the sheet,
    the shared strings and styles); the rows are then parsed as they are
    read, so a large sheet is never held as one tree. The n-th row given
    is sheet row n: rows missing from the file come as ``[]``. A row holds
    the cells up to its last stored cell, gaps filled with ``""`` (or
    ``None`` when ``typed``); trailing empty cells are not added.

    Values when not ``typed`` are the text stored in the file: shared and
    inline strings resolved, numbers as written (``"1.5"``, dates as day
    serials), booleans as ``"1"``/``"0"``, formula cells as their cached
    result. With ``typed``:

    - strings (shared, inline, formula results, errors such as
      ``"#N/A"``) as ``str``;
    - booleans as ``bool``;
    - numbers as ``int`` when written without a decimal point or
      exponent, else as ``Decimal`` read from the shortest float ``repr``
      (``0.1`` stays ``Decimal('0.1')``);
    - numbers in a date or time format as ``datetime`` (a serial below 1
      as ``time``; elapsed-time formats such as ``[h]:mm`` as
      ``timedelta``), honouring the 1904 date system;
    - empty cells as ``None``.

    With ``formulas`` a formula cell comes as :class:`XlsxFormula` (its
    formula and its cached value) instead of the value alone.

    Args:
        source: A path, the workbook's bytes, or a binary file.
        sheet: The sheet: an index among the worksheets (chart sheets
            left out; ``0`` is the first), an exact name, or a name prefix
            ending in ``*`` (sheet names cannot hold ``*``).
        typed: Give typed values instead of the stored text.
        formulas: Give formula cells as :class:`XlsxFormula`.
        max_rows: Stop after this many rows (``None``: all).
        max_columns: Leave out cells from this column on.
        max_part_size: The largest XML part read, unpacked, in bytes.
        max_unpacked_size: The largest unpacked workbook accepted (the
            sum of the declared member sizes; ``None``: not checked).

    Returns:
        An iterator of rows, each a list of values.

    Raises:
        XlsxError: (a ``ValueError``) When the file is not a readable
            workbook, the sheet does not exist, a part holds a DTD or is
            malformed, or a limit is exceeded; malformed sheet XML is only
            found while iterating.

    Example:
        >>> try:
        ...     list(xlsx_read_rows(b"not a zip"))
        ... except ValueError as error:
        ...     print(error)
        not an .xlsx workbook
    """
    with open_package(source, max_unpacked_size) as archive:
        workbook = read_workbook(archive, max_part_size)
        path = _pick(workbook, sheet)
        strings = read_shared_strings(
            archive, workbook.shared_strings, max_part_size
        )
        date_styles = (
            read_date_styles(archive, workbook.styles, max_part_size)
            if typed
            else {}
        )
        text = part_text(path, read_part(archive, path, max_part_size))
    cells = _Cells(strings, date_styles, workbook.date1904, typed, formulas)
    return _rows(path, text, cells, max_rows, max(0, max_columns))


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "xlsx_read_rows",
]
