# =============================================================================
# Docstring
# =============================================================================

"""
Rite CLI Entry Point
====================

Command-line interface entry point for the rite package.

Usage:
    python -m rite [command] [options]
    rite [command] [options]

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Sequence
import sys

# Import | Local Modules
from .cli import cli_main

# =============================================================================
# Main
# =============================================================================


def main(argv: Sequence[str] | None = None) -> int:
    """Main entry point for rite CLI (``argv`` defaults to sys.argv)."""
    return cli_main(argv)


if __name__ == "__main__":
    sys.exit(main())
