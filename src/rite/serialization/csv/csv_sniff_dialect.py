# =============================================================================
# Docstring
# =============================================================================

"""
CSV Sniff Dialect Module
========================

Detect the CSV dialect (delimiter, quoting) from the text itself.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import csv

# =============================================================================
# Functions
# =============================================================================


def csv_sniff_dialect(
    text: str,
    delimiters: str = ",;\t",
    sample_size: int = 4096,
) -> type[csv.Dialect] | csv.Dialect:
    r"""
    Return the CSV dialect of ``text``, or :class:`csv.excel` if unsure.

    ``;`` is as common as ``,`` in exports from locales with a decimal
    comma, so the delimiter is sniffed rather than assumed. The sample is
    cut at its last line break, so a half line does not confuse the
    sniffer.

    Args:
        text: The CSV text.
        delimiters: Candidate delimiters.
        sample_size: Leading characters handed to the sniffer.

    Returns:
        The sniffed dialect, or :class:`csv.excel`.

    Example:
        >>> csv_sniff_dialect("a;b\n1;2\n").delimiter
        ';'

    """
    sample = text[:sample_size].lstrip("\ufeff")
    if len(text) > sample_size and "\n" in sample:
        sample = sample[: sample.rindex("\n") + 1]
    try:
        return csv.Sniffer().sniff(sample, delimiters=delimiters)
    except csv.Error:
        return csv.excel


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "csv_sniff_dialect",
]
