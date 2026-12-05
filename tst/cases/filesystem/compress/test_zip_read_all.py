# =============================================================================
# Test: zip_read_all
# =============================================================================

"""
Tests for rite.filesystem.compress.zip_read_all.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import io
import warnings
import zipfile

# Import | Libraries
import pytest

# Import | Local Modules
from rite.filesystem.compress.zip_read_all import zip_read_all
from rite.filesystem.compress.zip_read_error import ZipReadError

# =============================================================================
# Helpers
# =============================================================================


def _zip(*members: tuple[str, bytes], deflate: bool = True) -> bytes:
    """A zip archive holding ``members`` (duplicates allowed)."""
    buf = io.BytesIO()
    method = zipfile.ZIP_DEFLATED if deflate else zipfile.ZIP_STORED
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        with zipfile.ZipFile(buf, "w", method) as archive:
            for name, body in members:
                archive.writestr(name, body)
    return buf.getvalue()


def _named(name: str) -> zipfile.ZipFile:
    """An open archive whose one member is called ``name`` exactly."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as out:
        out.writestr("x", b"x")
    archive = zipfile.ZipFile(io.BytesIO(buf.getvalue()))
    archive.infolist()[0].filename = name
    return archive


def _reason(data: bytes, **limits: int) -> str:
    """The reason zip_read_all refuses ``data``."""
    with pytest.raises(ZipReadError) as caught:
        zip_read_all(data, **limits)
    return caught.value.reason


# =============================================================================
# Test Functions
# =============================================================================


def test_reads_every_member_in_order() -> None:
    """File members come back by name, in archive order; folders skip."""
    data = _zip(("b.txt", b"B"), ("dir/", b""), ("dir/a.xml", b"<a/>"))
    assert zip_read_all(data) == {"b.txt": b"B", "dir/a.xml": b"<a/>"}
    assert list(zip_read_all(data)) == ["b.txt", "dir/a.xml"]


def test_sources() -> None:
    """Bytes, bytearray, a file object and an open ZipFile all work."""
    data = _zip(("a", b"1"))
    assert zip_read_all(bytearray(data)) == {"a": b"1"}
    assert zip_read_all(io.BytesIO(data)) == {"a": b"1"}
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        assert zip_read_all(archive) == {"a": b"1"}
        assert archive.fp is not None


def test_not_a_zip() -> None:
    """Bytes that are not a zip archive are refused."""
    with pytest.raises(ZipReadError) as caught:
        zip_read_all(b"not a zip")
    assert caught.value.reason == "not_zip"
    assert isinstance(caught.value.__cause__, zipfile.BadZipFile)
    assert isinstance(caught.value, ValueError)


def test_too_many_members() -> None:
    """More file members than allowed; folders do not count."""
    data = _zip(("a", b""), ("b", b""), ("c/", b""))
    assert zip_read_all(data, max_members=2) == {"a": b"", "b": b""}
    with pytest.raises(ZipReadError) as caught:
        zip_read_all(data, max_members=1)
    assert caught.value.reason == "members"
    assert caught.value.count == 2


@pytest.mark.parametrize(
    "name",
    [
        "/etc/passwd",
        "C:evil",
        "c:/evil",
        "a\\b",
        "../up",
        "a/../../up",
        "a/./b",
        "a/..",
        ".",
        "a\x00b",
    ],
)
def test_unsafe_names(name: str) -> None:
    """Absolute, drive, backslashed, dot-segment and NUL names refuse."""
    with pytest.raises(ZipReadError) as caught:
        zip_read_all(_named(name))
    assert caught.value.reason == "unsafe_name"
    assert caught.value.name == name


def test_dotted_names_that_are_safe() -> None:
    """Dots inside a segment are fine."""
    data = _zip(("a..b", b"1"), (".hidden", b"2"), ("x/...", b"3"))
    assert set(zip_read_all(data)) == {"a..b", ".hidden", "x/..."}


def test_duplicate_names() -> None:
    """A name that appears twice refuses the archive."""
    with pytest.raises(ZipReadError) as caught:
        zip_read_all(_zip(("a", b"1"), ("a", b"2")))
    assert caught.value.reason == "duplicate"
    assert caught.value.name == "a"


def test_member_size_measured_not_declared() -> None:
    """A member over the limit refuses, also when its header lies."""
    data = _zip(("big", b"x" * 1000))
    assert zip_read_all(data, max_member_size=1000) == {"big": b"x" * 1000}
    assert _reason(data, max_member_size=999) == "member_size"
    archive = zipfile.ZipFile(io.BytesIO(data))
    archive.getinfo("big").file_size = 10  # a lying header
    with pytest.raises(ZipReadError) as caught:
        zip_read_all(archive, max_member_size=100)
    assert caught.value.reason in {"member_size", "unreadable"}


def test_total_size() -> None:
    """All members together over the limit refuse."""
    data = _zip(("a", b"x" * 60), ("b", b"y" * 60))
    assert len(zip_read_all(data, max_total_size=120)) == 2
    with pytest.raises(ZipReadError) as caught:
        zip_read_all(data, max_total_size=119)
    assert caught.value.reason == "total_size"
    assert caught.value.name == "b"


def test_unreadable_member() -> None:
    """A corrupt member is reported as unreadable."""
    data = bytearray(_zip(("a", b"hello world " * 50)))
    start = data.index(b"PK\x03\x04") + 30 + 1
    data[start : start + 20] = b"\xff" * 20
    assert _reason(bytes(data)) == "unreadable"
