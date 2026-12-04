# =============================================================================
# Test: importing_load_class
# =============================================================================

"""
Tests for rite.reflection.importing.importing_load_class.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.reflection.importing.importing_load_class import (
    ClassImportError,
    importing_load_class,
)

# =============================================================================
# Test Class: ClassImportError
# =============================================================================


class TestClassImportError:
    """Tests for ClassImportError class."""

    def test_instantiation(self) -> None:
        """Test ClassImportError can be instantiated."""
        instance = ClassImportError("message")
        assert isinstance(instance, ClassImportError)
        assert isinstance(instance, ImportError)
        assert "message" in str(instance)


# =============================================================================
# Test Functions
# =============================================================================


def test_importing_load_class_valid_paths() -> None:
    """Test importing_load_class() with valid class paths."""

    ordered_dict_cls = importing_load_class("collections.OrderedDict")
    # Import | Standard Library
    from collections import OrderedDict

    assert ordered_dict_cls is OrderedDict

    path_cls = importing_load_class("pathlib.Path")
    # Import | Standard Library
    from pathlib import Path

    assert path_cls is Path


def test_importing_load_class_invalid_path_format() -> None:
    """Invalid path format should raise ClassImportError."""

    with pytest.raises(ClassImportError) as exc_info:
        importing_load_class("NotAValidPath")

    assert "Invalid path format" in str(exc_info.value)


def test_importing_load_class_missing_module() -> None:
    """Missing module should raise ClassImportError."""

    with pytest.raises(ClassImportError) as exc_info:
        importing_load_class("missing_module_xyz.MissingClass")

    assert "Could not import module 'missing_module_xyz'" in str(
        exc_info.value
    )
    assert isinstance(exc_info.value.__cause__, ModuleNotFoundError)


def test_importing_load_class_missing_class() -> None:
    """Existing module but missing class should raise ClassImportError."""

    with pytest.raises(ClassImportError) as exc_info:
        importing_load_class("pathlib.MissingClass")

    assert "has no class 'MissingClass'" in str(exc_info.value)


@pytest.mark.parametrize(
    "path", ["", "NoDots", ".relative.Class", "json.", "  ", "json..X"]
)
def test_importing_load_class_bad_formats(path: str) -> None:
    """Malformed paths raise ClassImportError, never ValueError/TypeError."""
    with pytest.raises(ClassImportError):
        importing_load_class(path)


def test_importing_load_class_not_a_class() -> None:
    """A function or value is refused."""
    with pytest.raises(ClassImportError, match="is not a class"):
        importing_load_class("json.dumps")
    with pytest.raises(ClassImportError, match="is not a class"):
        importing_load_class("math.pi")


def test_importing_load_class_wraps_import_error_inside_module(
    tmp_path, monkeypatch
) -> None:
    """An ImportError raised by the module's own imports is wrapped."""
    (tmp_path / "rite_broken_mod.py").write_text(
        "import rite_no_such_dep_xyz\n"
    )
    monkeypatch.syspath_prepend(str(tmp_path))
    with pytest.raises(ClassImportError, match="rite_broken_mod"):
        importing_load_class("rite_broken_mod.Thing")


def test_importing_load_class_non_string() -> None:
    """A non-string path is a TypeError."""
    with pytest.raises(TypeError):
        importing_load_class(None)  # type: ignore[arg-type]


def test_importing_load_class_strips_whitespace() -> None:
    """Surrounding whitespace from a settings file is ignored."""
    # Import | Standard Library
    import collections

    assert importing_load_class(" collections.OrderedDict\n") is (
        collections.OrderedDict
    )
