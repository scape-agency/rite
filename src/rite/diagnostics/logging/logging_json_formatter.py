# =============================================================================
# Docstring
# =============================================================================

"""
JSON Log Formatter
==================

A :class:`logging.Formatter` that writes one JSON object per record.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import json
import logging
import time
from typing import Any, Literal

# =============================================================================
# Constants
# =============================================================================

#: Standard :class:`logging.LogRecord` attributes; the rest are extras.
_RESERVED: frozenset[str] = frozenset(
    {
        "args",
        "asctime",
        "created",
        "exc_info",
        "exc_text",
        "filename",
        "funcName",
        "levelname",
        "levelno",
        "lineno",
        "message",
        "module",
        "msecs",
        "msg",
        "name",
        "pathname",
        "process",
        "processName",
        "relativeCreated",
        "stack_info",
        "taskName",
        "thread",
        "threadName",
    }
)

# =============================================================================
# Classes
# =============================================================================


class LoggingJSONFormatter(logging.Formatter):
    """
    Format log records as single-line JSON objects.

    Every line has ``timestamp`` (ISO-8601 UTC with milliseconds and a
    ``Z``, e.g. ``2026-12-04T09:15:02.417Z``), the level (under
    ``level_key``), ``logger`` and ``message``; ``exception`` and
    ``stack`` when the record carries ``exc_info`` / ``stack_info``. Keys
    passed with ``extra={...}`` are added at the top level (never
    replacing the fixed keys) or, with ``flatten_extra=False``, under
    ``"extra"``. Private extras (a leading ``_``) and the standard record
    attributes (including ``taskName``) are left out.

    Values JSON cannot encode are written with ``str()`` (``repr`` when
    that fails too), and NaN/infinity become strings, so the output is
    always valid JSON and formatting never raises.

    Args:
        fmt: Ignored for the JSON body; kept for ``dictConfig``.
        datefmt: Ignored; the timestamp is always ISO-8601 UTC.
        style: Passed to :class:`logging.Formatter`.
        validate: Passed to :class:`logging.Formatter`.
        flatten_extra: Put extras at the top level (default) or under
            ``"extra"``.
        level_key: Key for the level name, e.g. ``"severity"`` for
            Google Cloud Logging.
        sort_keys: Sort the keys of every line.
        ensure_ascii: Escape non-ASCII text (``json.dumps`` default).

    Example:
        >>> import logging
        >>> record = logging.LogRecord(
        ...     "app", logging.INFO, __file__, 1, "hi %s", ("you",), None
        ... )
        >>> record.created, record.msecs = 0.0, 0.0
        >>> record.user_id = 7
        >>> LoggingJSONFormatter().format(record)
        '{"timestamp": "1970-01-01T00:00:00.000Z", "level": "INFO", \
"logger": "app", "message": "hi you", "user_id": 7}'
    """

    def __init__(
        self,
        fmt: str | None = None,
        datefmt: str | None = None,
        style: Literal["%", "{", "$"] = "%",
        validate: bool = True,
        *,
        flatten_extra: bool = True,
        level_key: str = "level",
        sort_keys: bool = False,
        ensure_ascii: bool = True,
    ) -> None:
        """Initialise the formatter; see the class docstring."""
        super().__init__(fmt, datefmt, style, validate)
        self.flatten_extra = flatten_extra
        self.level_key = level_key
        self.sort_keys = sort_keys
        self.ensure_ascii = ensure_ascii

    def formatTime(  # noqa: N802 - logging.Formatter API name
        self, record: logging.LogRecord, datefmt: str | None = None
    ) -> str:
        """Return the record time as ISO-8601 UTC with milliseconds."""
        stamp = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(record.created))
        return f"{stamp}.{int(record.msecs):03d}Z"

    def format(self, record: logging.LogRecord) -> str:
        """Return the JSON line for ``record``."""
        payload: dict[str, Any] = {
            "timestamp": self.formatTime(record),
            self.level_key: record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        extras = {
            key: value
            for key, value in record.__dict__.items()
            if key not in _RESERVED and not key.startswith("_")
        }
        if extras and self.flatten_extra:
            for key, value in extras.items():
                payload.setdefault(key, value)
        elif extras:
            payload["extra"] = extras
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)
        elif record.exc_text:
            payload["exception"] = record.exc_text
        if record.stack_info:
            payload["stack"] = self.formatStack(record.stack_info)
        return self._dumps(payload)

    def _dumps(self, payload: dict[str, Any]) -> str:
        """Encode ``payload``; never raise."""
        try:
            return json.dumps(
                payload,
                default=_text,
                allow_nan=False,
                sort_keys=self.sort_keys,
                ensure_ascii=self.ensure_ascii,
            )
        except (TypeError, ValueError, RecursionError):
            # A circular structure, NaN or mixed-type keys: fall back to
            # the text of every value, which always encodes.
            safe = {key: _plain(value) for key, value in payload.items()}
            return json.dumps(
                safe,
                sort_keys=self.sort_keys,
                ensure_ascii=self.ensure_ascii,
            )


# =============================================================================
# Helpers
# =============================================================================


def _text(value: Any) -> str:
    """Return ``str(value)``, or ``repr`` when ``__str__`` raises."""
    try:
        return str(value)
    except Exception:  # noqa: BLE001 - a broken __str__ must not escape
        return _repr(value)


def _repr(value: Any) -> str:
    """Return ``repr(value)``, or a placeholder when that raises too."""
    try:
        return repr(value)
    except Exception:  # noqa: BLE001
        return f"<unrepresentable {type(value).__name__}>"


def _plain(value: Any) -> Any:
    """Keep JSON-safe scalars; turn anything else into text."""
    if value is None or isinstance(value, (bool, str)):
        return value
    if isinstance(value, int) and value.bit_length() < 10_000:
        # Larger ints exceed the int-to-str digit limit of json.dumps.
        return value
    if (
        isinstance(value, float)
        and value == value
        and abs(value) != float("inf")
    ):
        return value
    return _text(value)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "LoggingJSONFormatter",
]
