# Usage Examples

Short, runnable examples for the most used parts of rite. Every block runs
as shown; each `# ->` line is the result of the line above it; see the
[API reference](api/index.md) for the full list of functions.

## Cryptography

### UUIDs

```python
import uuid

from rite.crypto.uuid import (
    uuid_from_name,
    uuid_get_version,
    uuid_hex,
    uuid_is_valid,
)

len(uuid_hex())
# -> 32
uuid_from_name(uuid.NAMESPACE_DNS, "example.com")
# -> UUID('cfbff0d1-9375-5685-968c-48ce8b15ae17')
uuid_is_valid("cfbff0d1-9375-5685-968c-48ce8b15ae17")
# -> True
uuid_get_version("cfbff0d1-9375-5685-968c-48ce8b15ae17")
# -> 5
```

### Hashing and HMAC

```python
from rite.crypto.hash import hash_compare, hash_hmac, hash_json, hash_sha256

hash_sha256("hello")
# -> '2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824'
hash_hmac("secret-key", "message")
# -> '287a3bd8a4fc7731a94c722079055323644d8798bd291bf9878abc9b8fd4b1d0'
hash_json({"b": 2, "a": 1}) == hash_json({"a": 1, "b": 2})
# -> True
hash_compare(hash_sha256("hello"), hash_sha256("hello"))
# -> True
```

## Filesystem

### Files and folders

```python
from rite.filesystem import (
    file_read_text,
    file_write_text,
    folder_ensure_exists,
    folder_list_files,
    path_exists,
)

folder_ensure_exists("data")
file_write_text("data/notes.txt", "Hello, rite!")
path_exists("data/notes.txt")
# -> True
file_read_text("data/notes.txt")
# -> 'Hello, rite!'
sorted(path.name for path in folder_list_files("data"))
# -> ['notes.txt']
```

### Safe paths and file names

```python
from rite.filesystem import filename_sanitize, path_leaf, path_safe_join

path_safe_join("/srv/uploads", "avatars", "me.png")
# -> '/srv/uploads/avatars/me.png'
filename_sanitize("my report: final?.pdf")
# -> 'my_report_final.pdf'
path_leaf("/var/log/app/error.log")
# -> 'error.log'
```

`path_safe_join` raises an error when the result would leave the base
folder (for example `path_safe_join("/srv/uploads", "../etc/passwd")`).

## Text

### Slugs and case

```python
from rite.text.case import split_words, to_camel_case, to_snake_case
from rite.text.slug import slugify, unique_slug

slugify("Hello World! Ça va?")
# -> 'hello-world-ca-va'
unique_slug("report", ["report", "report-2"])
# -> 'report-3'
to_snake_case("HTTPResponseCode")
# -> 'http_response_code'
to_camel_case("user_id")
# -> 'userId'
split_words("parseXMLDocument")
# -> ['parse', 'XML', 'Document']
```

### Cleaning and truncating

```python
from rite.text import text_truncate
from rite.text.sanitize import one_line, strip_nul

one_line("first line\n  second   line")
# -> 'first line second line'
strip_nul("abc\x00def")
# -> 'abcdef'
text_truncate("The quick brown fox jumps", 15)
# -> 'The quick br...'
text_truncate("The quick brown fox jumps", 15, word_boundary=True)
# -> 'The quick...'
```

## Conversion and numbers

```python
from rite.conversion.types import (
    types_to_bool,
    types_to_bounded_int,
    types_to_int,
    types_to_percentage,
)
from rite.numeric.math import math_clamp

types_to_bool("yes")
# -> True
types_to_bool("maybe", default=False)
# -> False
types_to_int("42")
# -> 42
types_to_bounded_int("250", minimum=1, maximum=100)
# -> 100
types_to_percentage("45%")
# -> 45.0
math_clamp(15, 0, 10)
# -> 10
```

## Dates and durations

```python
from datetime import date

from rite.temporal import (
    calendar_add_business_days,
    calendar_easter_sunday,
    datetime_parse_iso,
    duration_format,
    duration_from_hours,
    duration_parse,
    format_iso8601,
)

duration_format(duration_from_hours(1.5))
# -> '1 hour 30 minutes'
duration_parse("2h30m")
# -> datetime.timedelta(seconds=9000)
calendar_add_business_days(date(2026, 12, 4), 3)
# -> datetime.date(2026, 12, 9)
calendar_easter_sunday(2027)
# -> datetime.date(2027, 3, 28)
format_iso8601(datetime_parse_iso("2026-12-04T10:30:00+01:00"))
# -> '2026-12-04T09:30:00+00:00'
```

## Collections

```python
from rite.collections import (
    LRUCache,
    dict_deep_get,
    dict_deep_set,
    dict_flatten,
    dict_pick,
    list_chunk,
    list_group_by,
    list_unique,
)

config = {"db": {"host": "localhost", "port": 5432}}
dict_deep_get(config, "db.port")
# -> 5432
dict_deep_set(config, "db.user", "admin")
dict_flatten(config)
# -> {'db.host': 'localhost', 'db.port': 5432, 'db.user': 'admin'}
dict_pick(config["db"], ["host", "port"])
# -> {'host': 'localhost', 'port': 5432}

list_chunk([1, 2, 3, 4, 5], 2)
# -> [[1, 2], [3, 4], [5]]
list_unique([3, 1, 3, 2, 1])
# -> [3, 1, 2]
list_group_by(["apple", "avocado", "banana"], lambda word: word[0])
# -> {'a': ['apple', 'avocado'], 'b': ['banana']}

cache = LRUCache(capacity=2)
cache.put("a", 1)
cache.put("b", 2)
cache.put("c", 3)
cache.get("a") is None  # evicted: least recently used
# -> True
cache.get("c")
# -> 3
```

## Serialization

```python
from rite.serialization import csv_neutralise_row, json_canonical, json_dumps

json_dumps({"name": "rite", "tags": ["utils"]})
# -> '{"name": "rite", "tags": ["utils"]}'
json_canonical({"b": 1, "a": [2, 1]})
# -> '{"a":[2,1],"b":1}'
csv_neutralise_row(["=SUM(A1:A9)", "plain", 42])
# -> ["'=SUM(A1:A9)", 'plain', 42]
```

## Network

```python
from rite.net.url import url_host_within, url_parse, url_with_query
from rite.net.validation import validation_is_email, validation_is_url

url_parse("https://example.com/path?q=1").netloc
# -> 'example.com'
url_with_query("https://example.com/search", q="rite", page=2)
# -> 'https://example.com/search?q=rite&page=2'
url_host_within("api.example.com", ["example.com"])
# -> True
validation_is_email("user@example.com")
# -> True
validation_is_url("example.com")
# -> False
```

## Functional helpers

```python
from rite.functional import (
    composition_pipe,
    memoization_memoize,
    predicates_negate,
)

shout = composition_pipe(str.strip, str.upper)
shout("  hello ")
# -> 'HELLO'

@memoization_memoize()
def square(number: int) -> int:
    return number * number

square(12)
# -> 144

is_empty = predicates_negate(bool)
is_empty("")
# -> True
```
