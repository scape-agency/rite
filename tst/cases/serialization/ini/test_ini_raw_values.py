# =============================================================================
# Test: INI raw values (no interpolation) and the DEFAULT section
# =============================================================================

"""
Tests that rite.serialization.ini helpers keep ``%`` raw and handle the
DEFAULT section.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from pathlib import Path

# Import | Local Modules
from rite.serialization.ini.ini_get import ini_get
from rite.serialization.ini.ini_read import ini_read
from rite.serialization.ini.ini_set import ini_set
from rite.serialization.ini.ini_write import ini_write

# =============================================================================
# Test Functions
# =============================================================================


def test_percent_round_trip(tmp_path: Path) -> None:
    """Values with % are written and read back unchanged."""
    path = tmp_path / "c.ini"
    ini_set(path, "s", "rate", "100%")
    ini_set(path, "s", "fmt", "%(name)s %Y")
    assert ini_get(path, "s", "rate") == "100%"
    assert ini_get(path, "s", "fmt") == "%(name)s %Y"
    assert ini_read(path) == {"s": {"rate": "100%", "fmt": "%(name)s %Y"}}


def test_write_percent_and_default(tmp_path: Path) -> None:
    """ini_write keeps % raw and accepts a DEFAULT section."""
    path = tmp_path / "w.ini"
    ini_write(path, {"DEFAULT": {"base": "50%"}, "a": {"x": "1"}})
    assert ini_get(path, "a", "base") == "50%"
    assert ini_read(path) == {"a": {"base": "50%", "x": "1"}}


def test_set_default_section(tmp_path: Path) -> None:
    """ini_set can write to the DEFAULT section."""
    path = tmp_path / "d.ini"
    ini_set(path, "DEFAULT", "shared", "y")
    ini_set(path, "s", "own", "z")
    assert ini_get(path, "s", "shared") == "y"
