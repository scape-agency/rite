# =============================================================================
# Test: folder_content_delete
# =============================================================================

"""
Tests for rite.filesystem.folder.folder_content_delete.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import logging
from pathlib import Path

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.folder.folder_content_delete import (
    delete_contents,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_delete_contents_removes_files_and_subfolders(tmp_path) -> None:
    """delete_contents should clear a folder but keep the folder itself."""
    root = tmp_path
    (root / "file1.txt").write_text("data1")
    subdir = root / "sub"
    subdir.mkdir()
    (subdir / "file2.txt").write_text("data2")

    delete_contents(root, dry_run=False, verbose=False)

    assert root.exists()
    assert root.is_dir()
    assert list(root.iterdir()) == []


def test_delete_contents_dry_run_does_not_delete(tmp_path) -> None:
    """delete_contents with dry_run must not modify the filesystem."""
    root = tmp_path
    file_path = root / "file.txt"
    file_path.write_text("content")

    delete_contents(root, dry_run=True, verbose=False)

    assert file_path.exists()


def test_delete_contents_errors_for_invalid_paths(tmp_path) -> None:
    """delete_contents should raise for missing folder or non-directory."""
    missing = tmp_path / "missing"
    with pytest.raises(FileNotFoundError):
        delete_contents(missing, dry_run=False, verbose=False)

    file_path = tmp_path / "not_a_dir.txt"
    file_path.write_text("x")
    with pytest.raises(NotADirectoryError):
        delete_contents(file_path, dry_run=False, verbose=False)


def test_delete_contents_symlink(tmp_path) -> None:
    """delete_contents should handle symlinks properly."""
    root = tmp_path
    target = root / "target"
    target.mkdir()
    symlink = root / "link"
    symlink.symlink_to(target)

    delete_contents(root, dry_run=False, verbose=False)

    assert root.exists()
    assert list(root.iterdir()) == []


def test_delete_contents_verbose_logs(tmp_path, caplog, capsys) -> None:
    """verbose=True logs each deletion and prints nothing."""
    root = tmp_path
    (root / "file.txt").write_text("content")
    subdir = root / "sub"
    subdir.mkdir()
    (subdir / "nested.txt").write_text("data")

    with caplog.at_level(logging.INFO):
        deleted = delete_contents(root, dry_run=False, verbose=True)

    assert deleted == [root / "file.txt", subdir]
    assert "Deleted file" in caplog.text
    assert "Deleted folder" in caplog.text
    assert capsys.readouterr().out == ""


def test_delete_contents_empty_folder(tmp_path) -> None:
    """delete_contents should handle empty folders gracefully."""
    root = tmp_path / "empty"
    root.mkdir()

    delete_contents(root, dry_run=False, verbose=False)

    assert root.exists()
    assert list(root.iterdir()) == []


def test_delete_contents_dry_run_logs(tmp_path, caplog) -> None:
    """A dry run logs and returns what would be deleted."""
    root = tmp_path
    (root / "file.txt").write_text("content")

    with caplog.at_level(logging.INFO):
        would = delete_contents(root, dry_run=True)

    assert would == [root / "file.txt"]
    assert "Would delete file" in caplog.text
    assert (root / "file.txt").exists()


def test_delete_contents_symlink_to_folder_not_followed(tmp_path) -> None:
    """A symlink to a folder is removed, its target kept."""
    target = tmp_path / "target"
    target.mkdir()
    (target / "keep.txt").write_text("x")
    root = tmp_path / "root"
    root.mkdir()
    (root / "link").symlink_to(target)

    delete_contents(root)

    assert not (root / "link").exists()
    assert (target / "keep.txt").exists()


def test_delete_contents_failure_logged_and_raised(
    tmp_path, caplog, monkeypatch
) -> None:
    """A failed deletion is logged and re-raised."""
    root = tmp_path
    (root / "file.txt").write_text("content")

    def fail(self, missing_ok=False):  # type: ignore[no-untyped-def]
        raise PermissionError("denied")

    monkeypatch.setattr(Path, "unlink", fail)
    with caplog.at_level(logging.ERROR), pytest.raises(PermissionError):
        delete_contents(root)
    assert "Failed to delete" in caplog.text
