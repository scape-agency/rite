# =============================================================================
# Test: csv_sniff_dialect
# =============================================================================

"""
Tests for rite.serialization.csv.csv_sniff_dialect.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import csv

# Import | Local Modules
from rite.serialization.csv.csv_sniff_dialect import csv_sniff_dialect

# =============================================================================
# Test Functions
# =============================================================================


def test_delimiters() -> None:
    """Comma, semicolon and tab are detected."""
    assert csv_sniff_dialect("a,b\n1,2\n").delimiter == ","
    assert csv_sniff_dialect("a;b\n1,5;2,5\n").delimiter == ";"
    assert csv_sniff_dialect("a\tb\n1\t2\n").delimiter == "\t"


def test_bom_ignored() -> None:
    """A leading byte order mark does not confuse the sniffer."""
    assert csv_sniff_dialect("\ufeffa;b\n1;2\n").delimiter == ";"


def test_sample_cut_at_line_break() -> None:
    """A long text is sampled up to its last full line."""
    text = "a;b\n" + "1;2\n" * 2000
    assert csv_sniff_dialect(text, sample_size=101).delimiter == ";"


def test_fallback_excel() -> None:
    """Unsniffable text gives csv.excel."""
    assert csv_sniff_dialect("") is csv.excel
    assert csv_sniff_dialect("single", delimiters="|") is csv.excel
