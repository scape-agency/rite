# =============================================================================
# Docstring
# =============================================================================

"""
Duration Parser
===============

Read a duration from user input, configuration or data imports.

Examples
--------
>>> from rite.temporal.duration import duration_parse
>>> duration_parse("1:30")
datetime.timedelta(seconds=5400)
>>> duration_parse("2h 15m")
datetime.timedelta(seconds=8100)

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import timedelta
import enum
import re
from typing import Any, Literal, overload, TypeVar

# =============================================================================
# Types
# =============================================================================

#: The unit of a bare number.
Unit = Literal["seconds", "minutes", "hours", "days"]

_D = TypeVar("_D")


class _Missing(enum.Enum):
    """No default given."""

    MISSING = enum.auto()


# =============================================================================
# Constants
# =============================================================================

_UNIT_SECONDS: dict[str, int] = {
    "seconds": 1,
    "minutes": 60,
    "hours": 3600,
    "days": 86400,
}

_COLON = re.compile(
    r"(?P<hours>[0-9]+):(?P<minutes>[0-9]{1,2})(?::(?P<seconds>[0-9]{1,2}))?"
)

_NUMBER = r"[0-9]+(?:\.[0-9]+)?|\.[0-9]+"

# Every number must carry a unit and the whole text must match, so "1h30"
# (trailing digits without a unit), a bare "m" and "1ms" stay invalid. Each
# group takes its own leading whitespace, so matching stays linear.
_UNITS = re.compile(
    rf"(?:(?P<days>{_NUMBER})\s*(?:days?|d))?"
    rf"(?:\s*(?P<hours>{_NUMBER})\s*(?:hours?|hrs?|h))?"
    rf"(?:\s*(?P<minutes>{_NUMBER})\s*(?:minutes?|mins?|m))?"
    rf"(?:\s*(?P<seconds>{_NUMBER})\s*(?:seconds?|secs?|s))?"
)

_PLAIN = re.compile(_NUMBER)

#: A comma between digits, read as a decimal point with ``decimal_comma``.
_DECIMAL_COMMA = re.compile(r"(?<=[0-9]),(?=[0-9])")

#: Hour units after which bare trailing digits are minutes (``1h30``).
_HOUR_UNITS: tuple[str, ...] = ("h", "hr", "hrs", "hour", "hours")

# =============================================================================
# Functions
# =============================================================================


def _trailing_minutes(body: str) -> str:
    """Give bare digits after an hour unit a minute unit (``1h30``)."""
    head = body.rstrip("0123456789")
    if not head or head == body:
        return body
    digits = body[len(head) :]
    head = head.rstrip()
    if not head.endswith(_HOUR_UNITS):
        return body
    return f"{head} {digits}m"


def _parse_text(
    text: str,
    bare_unit: str,
    decimal_comma: bool = False,
    trailing_minutes: bool = False,
) -> timedelta:
    """Parse a duration text; raise ``ValueError`` when it is none."""
    body = text.strip().lower()
    negative = body.startswith("-")
    if body[:1] in ("+", "-"):
        body = body[1:].lstrip()
    if decimal_comma:
        body = _DECIMAL_COMMA.sub(".", body)

    result: timedelta | None = None

    colon = _COLON.fullmatch(body)
    if colon:
        minutes = int(colon.group("minutes"))
        seconds = int(colon.group("seconds") or 0)
        if minutes >= 60 or seconds >= 60:
            raise ValueError(f"Cannot parse duration: {text!r}")
        result = timedelta(
            hours=int(colon.group("hours")), minutes=minutes, seconds=seconds
        )

    if result is None and body:
        units = _UNITS.fullmatch(
            _trailing_minutes(body) if trailing_minutes else body
        )
        if units and any(units.groups()):
            result = timedelta(
                days=float(units.group("days") or 0),
                hours=float(units.group("hours") or 0),
                minutes=float(units.group("minutes") or 0),
                seconds=float(units.group("seconds") or 0),
            )

    if result is None and _PLAIN.fullmatch(body):
        result = timedelta(seconds=float(body) * _UNIT_SECONDS[bare_unit])

    if result is None:
        raise ValueError(f"Cannot parse duration: {text!r}")
    return -result if negative else result


@overload
def duration_parse(
    value: Any,
    *,
    bare_unit: Unit = ...,
    number_unit: Unit = ...,
    decimal_comma: bool = ...,
    trailing_minutes: bool = ...,
) -> timedelta: ...


@overload
def duration_parse(
    value: Any,
    *,
    bare_unit: Unit = ...,
    number_unit: Unit = ...,
    decimal_comma: bool = ...,
    trailing_minutes: bool = ...,
    default: _D,
) -> timedelta | _D: ...


def duration_parse(
    value: Any,
    *,
    bare_unit: Unit = "minutes",
    number_unit: Unit = "hours",
    decimal_comma: bool = False,
    trailing_minutes: bool = False,
    default: Any = _Missing.MISSING,
) -> Any:
    """
    Parse a duration to a timedelta.

    Accepts:

    - a ``timedelta``: returned as it is.
    - an ``int`` or ``float``: a number of ``number_unit`` (hours by
      default).
    - ``"H:MM"`` or ``"H:MM:SS"`` (minutes and seconds below 60).
    - units: ``"2h 30m"``, ``"1.5h"``, ``"1d 2h"``, ``"45 min"``,
      ``"2 hours 15 minutes"``, ``"90s"``; days ``d``/``day``/``days``,
      hours ``h``/``hr``/``hrs``/``hour``/``hours``, minutes
      ``m``/``min``/``mins``/``minute``/``minutes``, seconds
      ``s``/``sec``/``secs``/``second``/``seconds``, any case.
    - a bare number in text: ``bare_unit`` (minutes by default).

    Text may carry a leading ``+`` or ``-`` that applies to the whole
    duration (``"-1:30"`` is minus 1 h 30 min). Only ASCII digits count.

    With ``decimal_comma`` a comma between digits is a decimal point
    (``"1,5"``, ``"1,5h 15m"``); with ``trailing_minutes`` bare digits
    after an hour unit are minutes (``"1h30"``, ``"1h 30"``). Both are off
    by default, so ``"1,5h"`` and ``"1h30"`` stay invalid unless asked
    for.

    Args:
        value: The duration.
        bare_unit: Unit of a bare number in text.
        number_unit: Unit of an ``int`` or ``float``.
        decimal_comma: Read a comma between digits as a decimal point.
        trailing_minutes: Read bare digits after an hour unit as minutes.
        default: Returned instead of raising for a value that is no
            duration.

    Returns:
        The duration, or ``default``.

    Raises:
        ValueError: For a value that is no duration (a bool, ``None``,
            NaN, an infinity, a value beyond ``timedelta.max``, trailing
            digits without a unit as in ``"1h30"``, ``"1:90"``) when no
            ``default`` is given, and for an unknown unit name.

    Examples:
        >>> duration_parse(2.5)
        datetime.timedelta(seconds=9000)
        >>> duration_parse("90")
        datetime.timedelta(seconds=5400)
        >>> duration_parse("90", bare_unit="seconds")
        datetime.timedelta(seconds=90)
        >>> duration_parse("soon", default=None) is None
        True
        >>> duration_parse("1,5", bare_unit="hours", decimal_comma=True)
        datetime.timedelta(seconds=5400)
        >>> duration_parse("1h30", trailing_minutes=True)
        datetime.timedelta(seconds=5400)
    """
    for unit in (bare_unit, number_unit):
        if unit not in _UNIT_SECONDS:
            raise ValueError(f"Unknown unit: {unit!r}")

    try:
        if isinstance(value, timedelta):
            return value
        if isinstance(value, bool):
            raise ValueError(f"Cannot parse duration: {value!r}")
        if isinstance(value, (int, float)):
            return timedelta(seconds=value * _UNIT_SECONDS[number_unit])
        if isinstance(value, str):
            return _parse_text(
                value, bare_unit, decimal_comma, trailing_minutes
            )
        raise ValueError(f"Cannot parse duration: {value!r}")
    except (ValueError, OverflowError) as exc:
        if default is not _Missing.MISSING:
            return default
        raise ValueError(f"Cannot parse duration: {value!r}") from exc


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["Unit", "duration_parse"]
