---
title: Temporal API
description: Date, time, duration, timezone and calendar helpers from rite.temporal.
keywords: python datetime, duration, timezone, calendar, rite.temporal
---

# Temporal Module

The `rite.temporal` package provides date, time, duration, timezone and
calendar helpers built on the Python standard library.

## Overview

This section introduces the temporal helpers at a high level. Each
submodule page contains the detailed API reference.

## Submodules

-   [Datetime](temporal/datetime.md): Work with aware and naive
    datetimes.
-   [Duration](temporal/duration.md): Represent durations and time spans.
-   [Timezone](temporal/timezone.md): Timezone utilities.
-   [Calendar](temporal/calendar.md): Calendar and date range helpers.
-   [Formatting](temporal/formatting.md): Date and time formatting
    utilities.

## Examples

```python
from datetime import date

from rite.temporal import (
    calendar_add_business_days,
    datetime_now,
    duration_format,
    duration_from_hours,
    format_iso8601,
)

now = datetime_now()
stamp = format_iso8601(now)
three_hours = duration_from_hours(3)
label = duration_format(three_hours)  # "3 hours"
due = calendar_add_business_days(date(2026, 12, 4), 3)  # 2026-12-09
```
