# =============================================================================
# Test: zip_read_member
# =============================================================================

"""
Tests for rite.filesystem.compress.zip_read_member.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import io
import zipfile

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.compress.zip_read_member import zip_read_member

# =============================================================================
# Helpers
# =============================================================================


def _archive(**members: bytes) -> zipfile.ZipFile:
    """Return an open archive holding ``members`` (deflated)."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, data in members.items():
            archive.writestr(name, data)
        archive.writestr("folder/", b"")
    return zipfile.ZipFile(buffer)


# =============================================================================
# Test Functions
# =============================================================================


def test_reads_member() -> None:
    """A member under the limits is returned."""
    archive = _archive(a=b"hello")
    assert zip_read_member(archive, "a") == b"hello"
    assert zip_read_member(archive, "a", max_size=5, max_ratio=100) == (
        b"hello"
    )


def test_missing_and_folder() -> None:
    """Missing members and folders give None, or raise when strict."""
    archive = _archive(a=b"x")
    assert zip_read_member(archive, "nope") is None
    assert zip_read_member(archive, "folder/") is None
    with pytest.raises(KeyError):
        zip_read_member(archive, "nope", strict=True)
    with pytest.raises(ValueError, match="is a folder"):
        zip_read_member(archive, "folder/", strict=True)


def test_declared_size_limit() -> None:
    """A member declared larger than the limit is refused."""
    archive = _archive(big=b"a" * 100)
    assert zip_read_member(archive, "big", max_size=99) is None
    with pytest.raises(ValueError, match="too large"):
        zip_read_member(archive, "big", max_size=99, strict=True)


def test_ratio_limit() -> None:
    """A suspicious compression ratio is refused."""
    archive = _archive(bomb=b"\x00" * 100_000)
    assert zip_read_member(archive, "bomb", max_size=10**6) is not None
    with pytest.raises(ValueError, match="compression ratio"):
        zip_read_member(
            archive,
            "bomb",
            max_size=10**6,
            max_ratio=10,
            strict=True,
        )


def test_lying_size_stops_at_limit() -> None:
    """A member whose declared size lies is stopped while streaming."""
    archive = _archive(lie=b"b" * 200_000)
    info = archive.getinfo("lie")
    info.file_size = 10
    assert zip_read_member(archive, "lie", max_size=100) is None
    with pytest.raises((ValueError, zipfile.BadZipFile)):
        zip_read_member(archive, "lie", max_size=100, strict=True)


def test_streamed_size_check(monkeypatch: pytest.MonkeyPatch) -> None:
    """The streamed byte count is checked against the limit too."""
    archive = _archive(a=b"c" * 1000)
    real_getinfo = archive.getinfo

    def small_getinfo(name: str) -> zipfile.ZipInfo:
        info = real_getinfo(name)
        info.file_size = 1
        return info

    monkeypatch.setattr(archive, "getinfo", small_getinfo)
    monkeypatch.setattr(
        archive,
        "open",
        lambda info, mode="r": io.BytesIO(b"c" * 1000),
    )
    with pytest.raises(ValueError, match="more than 10 bytes"):
        zip_read_member(archive, "a", max_size=10, strict=True)
