# =============================================================================
# Test: csv_text
# =============================================================================

"""
Tests for rite.serialization.csv.csv_text.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import csv
import io

# Import | Local Modules
from rite.serialization.csv.csv_text import csv_text

# =============================================================================
# Test Functions
# =============================================================================


def test_document() -> None:
    """Header and rows, CRLF endings, quoting only when needed."""
    text = csv_text(["name", "n"], [["=cmd", -1], ["a,b", None]])
    assert text == 'name,n\r\n\'=cmd,-1\r\n"a,b",\r\n'


def test_quotes_and_line_breaks() -> None:
    """Quotes are doubled; line breaks are quoted; round trip works."""
    rows = [['say "hi"', "line\nbreak"]]
    text = csv_text(None, rows)
    assert text == '"say ""hi""","line\nbreak"\r\n'
    assert list(csv.reader(io.StringIO(text))) == rows


def test_options() -> None:
    """delimiter, newline, bom and neutralise options."""
    assert csv_text(["a", "b"], [], delimiter=";", newline="\n") == "a;b\n"
    assert csv_text(["a"], [], bom=True) == "\ufeffa\r\n"
    assert csv_text(None, [["=x", None]], neutralise=False) == "=x,\r\n"
    assert csv_text(None, [["-5"]], keep_number_strings=True) == "-5\r\n"
    assert csv_text(None, []) == ""


def test_header_neutralised() -> None:
    """Header cells are neutralised too."""
    assert csv_text(["=evil"], []) == "'=evil\r\n"
