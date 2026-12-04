# =============================================================================
# Test: JsonEncoder
# =============================================================================

"""
Tests for rite.serialization.json.json_encoder.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import dataclasses
import datetime
from decimal import Decimal
import enum
import json
from pathlib import PurePosixPath
from uuid import UUID

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.json.json_encoder import JsonEncoder

# =============================================================================
# Helpers
# =============================================================================


class _Color(enum.Enum):
    RED = "red"


@dataclasses.dataclass
class _Point:
    x: int
    y: int


class _HasToDict:
    def to_dict(self) -> dict[str, int]:
        return {"a": 1}


class _Secret:
    def __init__(self) -> None:
        self._password = "hunter2"

    def __str__(self) -> str:
        return "<secret>"


def _dumps(value: object, **kwargs: object) -> str:
    return json.dumps(value, cls=JsonEncoder, **kwargs)  # type: ignore[arg-type]


# =============================================================================
# Test Functions
# =============================================================================


def test_dates_and_times() -> None:
    """Dates, datetimes and times are ISO 8601."""
    aware = datetime.datetime(2024, 5, 1, 10, 0, tzinfo=datetime.timezone.utc)
    assert _dumps(
        [datetime.date(2024, 5, 1), aware, datetime.time(9, 30)]
    ) == ('["2024-05-01", "2024-05-01T10:00:00+00:00", "09:30:00"]')


@pytest.mark.parametrize(
    ("delta", "expected"),
    [
        (
            datetime.timedelta(days=1, hours=2, minutes=3, seconds=4),
            "P1DT02H03M04S",
        ),
        (
            datetime.timedelta(seconds=1, microseconds=5),
            "P0DT00H00M01.000005S",
        ),
        (datetime.timedelta(hours=-1), "-P0DT01H00M00S"),
    ],
)
def test_timedelta(delta: datetime.timedelta, expected: str) -> None:
    """Durations are ISO 8601 durations."""
    assert _dumps(delta) == f'"{expected}"'


def test_decimal_text_or_float() -> None:
    """Decimals are text by default, floats on request."""
    assert _dumps(Decimal("1.10")) == '"1.10"'
    assert _dumps(Decimal("1.5"), decimal_as_float=True) == "1.5"

    class _FloatEncoder(JsonEncoder):
        decimal_as_float = True

    assert json.dumps(Decimal("2.5"), cls=_FloatEncoder) == "2.5"


def test_simple_types() -> None:
    """UUIDs, paths, sets, bytes, enums, dataclasses and to_dict()."""
    uid = UUID("12345678-1234-5678-1234-567812345678")
    assert _dumps(uid) == f'"{uid}"'
    assert _dumps(PurePosixPath("/a/b")) == '"/a/b"'
    assert _dumps({3, 1, 2}) == "[1, 2, 3]"
    assert _dumps(frozenset({"b", "a"})) == '["a", "b"]'
    assert _dumps(b"caf\xc3\xa9\xff") == '"caf\\u00e9\\ufffd"'
    assert _dumps(memoryview(b"ab")) == '"ab"'
    assert _dumps(_Color.RED) == '"red"'
    assert _dumps(_Point(1, 2)) == '{"x": 1, "y": 2}'
    assert _dumps(_HasToDict()) == '{"a": 1}'


def test_unsortable_set_kept_as_list() -> None:
    """A set of mixed types becomes an unsorted list."""
    assert sorted(json.loads(_dumps({1, "a"})), key=str) == [1, "a"]


def test_fallback_str_or_raise() -> None:
    """Unknown objects become str() by default, never their attributes."""
    assert _dumps(_Secret()) == '"<secret>"'
    assert "hunter2" not in _dumps(_Secret())
    with pytest.raises(TypeError):
        _dumps(_Secret(), str_fallback=False)
    with pytest.raises(TypeError):
        _dumps(_Point, str_fallback=False)
