---
title: Net SSE API
description: Server-sent event helpers from rite.net.sse.
keywords: python server-sent events, sse, text/event-stream
---

# Server-Sent Events

The rite.net.sse submodule writes `text/event-stream` events: one
frame with its `id`, `event`, `retry` and `data` fields, and data
split on the format's own line breaks only.

::: rite.net.sse
options:
show_root_heading: true
show_source: false
heading_level: 2

## Example

```python
import json

from rite.net.sse import sse_frame

frame = sse_frame("delta", json.dumps({"text": "hi"}), id="7")
# 'id: 7\nevent: delta\ndata: {"text": "hi"}\n\n'
body = frame.encode("utf-8")
```
