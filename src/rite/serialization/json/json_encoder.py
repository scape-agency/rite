# =============================================================================
# Docstring
# =============================================================================

"""
JSON Encoder Module
===================

A ``json.JSONEncoder`` for the common non-JSON types, without Django.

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
from pathlib import PurePath
from typing import Any
from uuid import UUID

# =============================================================================
# Helper Functions
# =============================================================================


def _duration(value: datetime.timedelta) -> str:
    """Return ``value`` as an ISO 8601 duration (``P1DT02H03M04S``)."""
    sign = "-" if value < datetime.timedelta(0) else ""
    value = abs(value)
    minutes, seconds = divmod(value.seconds, 60)
    hours, minutes = divmod(minutes, 60)
    micro = f".{value.microseconds:06d}" if value.microseconds else ""
    return (
        f"{sign}P{value.days}DT{hours:02d}H{minutes:02d}M{seconds:02d}"
        f"{micro}S"
    )


# =============================================================================
# Classes
# =============================================================================


class JsonEncoder(json.JSONEncoder):
    """
    Encode dates, decimals, UUIDs, sets, paths, bytes and more.

    - ``datetime``, ``date``, ``time``: ISO 8601 text;
    - ``timedelta``: ISO 8601 duration (``P1DT02H03M04S``);
    - ``Decimal``: text (lossless), or a float with ``decimal_as_float``;
    - ``UUID``, ``pathlib`` paths: text;
    - ``set``/``frozenset``: a list, sorted when the items allow it;
    - ``bytes``/``bytearray``/``memoryview``: UTF-8 text (bad bytes
      replaced);
    - ``Enum``: its value; dataclass instances: ``dataclasses.asdict``;
    - an object with a ``to_dict()`` method: its result;
    - anything else: ``str(o)``, or ``TypeError`` with
      ``str_fallback=False`` (an object's attribute dict is never dumped).

    The switches are class attributes (subclass to change them) and
    keyword arguments, so ``json.dumps(data, cls=JsonEncoder,
    decimal_as_float=True)`` works.

    Example:
        >>> import datetime, json
        >>> json.dumps({"d": datetime.date(2024, 5, 1)}, cls=JsonEncoder)
        '{"d": "2024-05-01"}'

    """

    #: Emit ``Decimal`` as ``float`` instead of text.
    decimal_as_float: bool = False

    #: Encode unknown objects as ``str(o)`` instead of raising.
    str_fallback: bool = True

    def __init__(
        self,
        *args: Any,
        decimal_as_float: bool | None = None,
        str_fallback: bool | None = None,
        **kwargs: Any,
    ) -> None:
        """Create the encoder; ``None`` keeps the class attribute."""
        super().__init__(*args, **kwargs)
        if decimal_as_float is not None:
            self.decimal_as_float = decimal_as_float
        if str_fallback is not None:
            self.str_fallback = str_fallback

    def default(self, o: Any) -> Any:  # noqa: C901
        """Return a JSON-serialisable stand-in for ``o``."""
        if isinstance(o, (datetime.datetime, datetime.date, datetime.time)):
            return o.isoformat()
        if isinstance(o, datetime.timedelta):
            return _duration(o)
        if isinstance(o, Decimal):
            return float(o) if self.decimal_as_float else str(o)
        if isinstance(o, (UUID, PurePath)):
            return str(o)
        if isinstance(o, (set, frozenset)):
            try:
                return sorted(o)
            except TypeError:
                return list(o)
        if isinstance(o, (bytes, bytearray, memoryview)):
            return bytes(o).decode("utf-8", errors="replace")
        if isinstance(o, enum.Enum):
            return o.value
        if dataclasses.is_dataclass(o) and not isinstance(o, type):
            return dataclasses.asdict(o)
        to_dict = getattr(o, "to_dict", None)
        if callable(to_dict):
            return to_dict()
        if self.str_fallback:
            return str(o)
        return super().default(o)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "JsonEncoder",
]
