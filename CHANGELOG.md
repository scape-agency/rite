# Changelog

All notable changes to this project will be documented in this file.

## [0.7.0](https://github.com/scape-agency/rite/compare/v0.6.0...v0.7.0) (2026-12-06)

### ✨ Features

* text: Add `sql_quote_identifier(name, *, dialect="ansi", max_bytes=None)`:
  a double-quoted (MySQL: backticked) identifier with inner quotes
  doubled; empty names, NUL, lone surrogates and names over `max_bytes`
  (PostgreSQL: 63) raise `ValueError`.
* text: Add `sql_quote_literal(value, *, dialect="ansi")`: `NULL`,
  `TRUE`/`FALSE`, numbers (a negative one in parentheses, so `1-` plus
  it cannot become a `--` comment) and single-quoted strings with
  quotes doubled (MySQL: backslashes too); NaN, infinities and NUL
  raise `ValueError`, other types `TypeError`.
* text: Add `text_redact_emails(text, *, replacement=EMAIL_REDACTED)`,
  which replaces every word with an inner `@` in linear time (the
  regular expression it replaces took seconds on 40,000 characters).
* text: Add `text_language_code(tag)`: the primary language subtag of
  a BCP 47 or POSIX tag (`nl_NL.UTF-8@euro` gives `nl`), or `""` for
  anything that is not two to eight ASCII letters (`C`, `POSIX`,
  paths, markup).
* text: Add `text_similarity(a, b, *, max_length=None)`: one minus the
  Levenshtein distance over the longer length.
* text: Add `text_is_isbn(value)`: ISBN-10 or ISBN-13 (978/979) with
  its check digit, ASCII digits only and the whole text matched.
* text: Add `text_truncate_middle(text, max_length, ellipsis="...")`,
  which keeps both ends and is never longer than `max_length`.
* net: Add `sse_frame(event, data, *, id=None, retry=None)` and
  `sse_lines(data)` in the new `rite.net.sse`: one
  `text/event-stream` event with a `data:` line per line of data,
  split on CRLF, CR and LF only (not U+2028 and the other
  `splitlines` breaks); a line break in `event` or `id`, a NUL in
  `id` or a negative `retry` raise `ValueError`.
* net: Add `http_validators_from_stat(stat)`: a quoted ETag from size,
  modification time and inode, and an aware `Last-Modified` in whole
  seconds.
* numeric: Add `coordinates_validate(lat, lon)`, which returns floats
  and raises for NaN, infinities, booleans, strings and values out of
  range.
* numeric: Add `coordinates_wrap_degrees(value, *, signed=False)`: an
  angle folded exactly into `[0, 360)` or `[-180, 180)`, never `360.0`
  or `-0.0`.
* numeric: Add `coordinates_utm_zone(*, lat, lon)` with the Norway and
  Svalbard exceptions; keyword-only arguments.
* numeric: Add `rounding_nice(value, *, steps=NICE_STEPS, down=False)`
  (1, 2, 2.5 or 5 times a power of ten, exact near powers of ten) and
  `rounding_nice_ticks(low, high, count=5)` (exact decimal ticks; NaN,
  infinities and ranges no float step fits raise `ValueError`).
* numeric: Add `vector_pack_f32(vector)` and `vector_unpack_f32(blob)`:
  little-endian float32 bytes; NaN, infinities and values beyond
  float32 raise `ValueError` both ways.
* temporal: Add `duration_parse_rate(rate)`: `"100/hour"` gives
  `(100, 3600)`; named periods (`s`, `sec`, `m`, `min`, `h`, `hr`, `d`,
  `day`, long forms and plurals) or whole seconds, `None` for no rate,
  `ValueError` for anything else (no first-letter guessing, ASCII
  digits only).
* temporal: Add `duration_format_timestamp(seconds, *, separator=".")`:
  `hh:mm:ss.mmm` (WebVTT), `,` (SubRip) or without milliseconds;
  negative, NaN and infinite times raise `ValueError`.
* filesystem: Add `file_age_seconds(path)`: seconds since the last
  modification (at least `0.0`), `None` when the path cannot be read.
* serialization: Add `json_depth_exceeds(value, limit)`, which walks
  with its own stack (no `RecursionError`, a self-containing list is
  too deep).
* serialization: Add `isobmff_boxes(data, start=0, end=None, *, strict=True)`
  in the new `rite.serialization.isobmff`: `(type, start, body, end)`
  per box with 64-bit sizes, `uuid` user types and size 0; a
  truncated or undersized box raises `ValueError` (or ends the walk).
* serialization: Add `riff_chunk(fourcc, body)` in the new
  `rite.serialization.riff`: FourCC, little-endian size and data padded
  to an even length.
* conversion: Add `types_to_hashable(value, *, max_depth=100)`: tagged,
  sorted tuples for dicts, lists and sets; every NaN is `("nan",)` and
  `True` is `("bool", True)`; deeper nesting raises `ValueError`.

### 🐛 Bug Fixes

* filesystem: Make `path_exists`, `path_is_dir` and `path_is_file`
  return `False` for a path that cannot be checked (a name too long
  for the file system, a folder without permission, a NUL character)
  instead of raising, as `os.path.exists` does; `Path.exists()` raises
  `OSError` for those on Python 3.13 and older.

## [0.6.0](https://github.com/scape-agency/rite/compare/v0.5.0...v0.6.0) (2026-12-05)

Stable release of 0.6.0-beta.1 and 0.6.0-beta.2: the changes are listed under those two betas below.

## [0.6.0-beta.2](https://github.com/scape-agency/rite/compare/v0.6.0-beta.1...v0.6.0-beta.2) (2026-12-05)

### 🐛 Bug Fixes

* **system:** process_kill_group works without process groups (Windows) ([187a8f5](https://github.com/scape-agency/rite/commit/187a8f5b40369e312b060fb3715d2625adf86d8b))

### 📚 Documentation

* **collections:** dict_check_keys example without a misspelt key ([3f66072](https://github.com/scape-agency/rite/commit/3f6607211545237d0aae3b9ce12b9a3cdaa198ee))

## [0.6.0-beta.1](https://github.com/scape-agency/rite/compare/v0.5.0...v0.6.0-beta.1) (2026-12-05)

### ✨ Features

* **collections:** dict_check_keys ([c281824](https://github.com/scape-agency/rite/commit/c281824fc13c0283b74f7927f818fe6fff4d8e9b))
* **conversion:** types_int_to_bytes, formats_base64url_uint and types_to_tuple(split_strings=) ([b6053c9](https://github.com/scape-agency/rite/commit/b6053c9d050f0452c80d271e3e359aa67cadc251))
* **crypto:** uuid_parse and random_password ([6778adc](https://github.com/scape-agency/rite/commit/6778adc270dad9f49abcbb9a66327c0737d8f756))
* **filesystem:** filename_random ([60fffa6](https://github.com/scape-agency/rite/commit/60fffa6c9b3dda0677604977d122a77b69c11900))
* **functional:** asyncio_run_sync and asyncio_keep_alive ([e4e682d](https://github.com/scape-agency/rite/commit/e4e682da422d20da2bf4cb7d4bdf2667c79ecc3a))
* **markup:** xml_local_name, js_json, pdf_escape_text, markdown_code_span and svg_length_px ([f926fb0](https://github.com/scape-agency/rite/commit/f926fb03f6954098addc207decb591693ff23fb4))
* **net:** mime_is_json, http_header_is_safe, http_parse_etag and email_parse_tag_list ([919264a](https://github.com/scape-agency/rite/commit/919264a07fa4d69b4f327dbce8c6bbabe1545d22))
* **numeric:** planar geometry, vector_normalize, coordinates_bearing, range_overlap, solver, format_decimal_plain ([18553b0](https://github.com/scape-agency/rite/commit/18553b0fb5b2318886dd1a1e3e44d960665b9d88))
* **reflection:** signature keyword checks, importing_is_available, attributes_get_field, inspection_qualified_name ([ac12f6d](https://github.com/scape-agency/rite/commit/ac12f6d2aff38c7136a2458a140787abeedba222))
* **serialization:** png_chunk, json_equal, json_loads_strict and json_schema_type_matches ([41b8a48](https://github.com/scape-agency/rite/commit/41b8a48fdc23a0f7cee05fab2791119dcbcefd50))
* **system:** process_kill_group, process_prlimit_command and process_malloc_trim ([c9a3ca0](https://github.com/scape-agency/rite/commit/c9a3ca04171e3fec66555d71c8e41caf69e8946c))
* **temporal:** timezone_assume_utc, timezone_to_naive_utc, datetime_parse_rfc3339 and duration_parse_timestamp ([88a6c36](https://github.com/scape-agency/rite/commit/88a6c36e571b018aad47526d65a083e5d9350bc9))
* **text:** text_mask, strip_unprintable, is_secret_name, sql_like_escape, text_require_identifier, text_levenshtein ([f93a906](https://github.com/scape-agency/rite/commit/f93a9062f65a4a37ae81a5f471b08dc6b002f11f))

### 🐛 Bug Fixes

* **filesystem:** mimetype_sniff reads the HEIF brand mif2 ([2617466](https://github.com/scape-agency/rite/commit/261746647990b4b15ac032bb9cf79c3ab47779af))
* **markup:** js_string escapes <, > and & so </script> cannot end a script ([fc1c95f](https://github.com/scape-agency/rite/commit/fc1c95fa15cf1ceecd284869c84b528705bc74fb))
* **text:** text_clip folds CRLF and CR to LF ([5a5c1f6](https://github.com/scape-agency/rite/commit/5a5c1f6499166f2e9f21ef6b2d8122179f305738))

## [0.5.0](https://github.com/scape-agency/rite/compare/v0.4.0...v0.5.0) (2026-12-05)

Stable release of 0.4.1-beta.1 and 0.5.0-beta.1: the changes are listed under those two betas below.

## [0.5.0-beta.1](https://github.com/scape-agency/rite/compare/v0.4.1-beta.1...v0.5.0-beta.1) (2026-12-05)

### ✨ Features

* **serialization:** XlsxError.reason says why a workbook was refused ([aeb5367](https://github.com/scape-agency/rite/commit/aeb5367cae9562de7e6e0d1238992634b9548235))

### 🐛 Bug Fixes

* **net:** url_is_local_path refuses non-ASCII white space such as NEL ([87f1e20](https://github.com/scape-agency/rite/commit/87f1e202adb4928ca298cbe519ed44cee827bb73))
* **temporal:** version-independent calendar_weekday doctests ([ec19b98](https://github.com/scape-agency/rite/commit/ec19b98458e75e7e095dc20febdf0eba0d094d8c))

### 📚 Documentation

* **net:** raw docstring for url_hostname (pydocstyle D301) ([2523a88](https://github.com/scape-agency/rite/commit/2523a8831c623cb60dd8850107b34c37e937b6d0))

## [0.4.1-beta.1](https://github.com/scape-agency/rite/compare/v0.4.0...v0.4.1-beta.1) (2026-12-05)

### 🐛 Bug Fixes

* **net:** request_open_public falls back to the next vetted address ([3c7b813](https://github.com/scape-agency/rite/commit/3c7b813fffffd9339e4555dd97312f0a9a277ec1))
* **net:** url_hostname refuses tab, CR and LF in the authority ([831828f](https://github.com/scape-agency/rite/commit/831828fea3f5ce03e4213add4ec32810662a2146))

## [0.4.0](https://github.com/scape-agency/rite/compare/v0.3.1...v0.4.0) (2026-12-05)

Stable release of 0.4.0-beta.1 and 0.4.0-beta.2: the changes are listed under those two betas below.

## [0.4.0-beta.2](https://github.com/scape-agency/rite/compare/v0.4.0-beta.1...v0.4.0-beta.2) (2026-12-05)

### 🐛 Bug Fixes

* close the spooled file when seeding it fails; drop a dead int() fallback in the xlsx reader ([bb444b5](https://github.com/scape-agency/rite/commit/bb444b5374aa854a2b8138347d2767e346fcf4f4))

### ✅ Tests

* xlsx edge cases and two helper branches, close spooled files in gzip tests ([3d5cc1c](https://github.com/scape-agency/rite/commit/3d5cc1c11a2ea8c7489f43bf731ffd825fcd66dd))

### 📦 Build

* mypy 2.4.1 in the pre-commit hook, drop unused mypy.ini sections ([4e49c32](https://github.com/scape-agency/rite/commit/4e49c327ded36252bfc8b9b06e06d446c37f6c05))

## [0.4.0-beta.1](https://github.com/scape-agency/rite/compare/v0.3.1...v0.4.0-beta.1) (2026-12-05)

### ✨ Features

* **conversion:** formats_text_decode honours UTF-16/32 BOMs, strict and max_size ([8d07b41](https://github.com/scape-agency/rite/commit/8d07b413e049f6852314de16a378d2b7089e8165))
* **conversion:** types_is_number and types_to_finite_float ([9b8a7dd](https://github.com/scape-agency/rite/commit/9b8a7dd86042aae83fe449c84f179ce21dc6b353))
* **conversion:** types_to_bool reads j/waar/onwaar and takes word sets ([b90ff8b](https://github.com/scape-agency/rite/commit/b90ff8baa090cb512d538848055d57a390f6bfba))
* csv_unneutralise, one_line(controls=) and has_nul ([f3a44af](https://github.com/scape-agency/rite/commit/f3a44af11fbde2e0ced21ce15d561be81b8ad473))
* **filesystem:** zip_read_all, a bounded all-members zip reader ([3489566](https://github.com/scape-agency/rite/commit/3489566dc03256a55f4412986496caca3eb137e0))
* format_date_long, js_string, js_comment, xlsx_sheet_name and xlsx_column_letter ([a81bdb4](https://github.com/scape-agency/rite/commit/a81bdb48b404d09540b0b3169961605b790c1e11))
* http_parse_range, url_host_matches, env_json and html_code_spans ([6593d03](https://github.com/scape-agency/rite/commit/6593d036bb5ec280a41cb707500df80665b3f196))
* **markup:** ical_unfold_lines joins folded iCalendar content lines ([0e255e9](https://github.com/scape-agency/rite/commit/0e255e99a6ac75c5633341a87cee9fa138bc4811))
* **markup:** sanitize_css and css_import_targets ([e5cea70](https://github.com/scape-agency/rite/commit/e5cea7030888247c91849a13ed792b8a13a8d120))
* **numeric:** conversion_parse_decimal and conversion_looks_like_number ([0753a12](https://github.com/scape-agency/rite/commit/0753a12dae807c147bfea8ed3147128fd152366d))
* **serialization:** csv_count_delimiter picks the delimiter from the header line ([baf8418](https://github.com/scape-agency/rite/commit/baf8418a8789160d390e66932611c0c6d2dba624))
* **serialization:** stdlib xlsx reader (xlsx_read_rows, xlsx_sheet_names) ([2c74123](https://github.com/scape-agency/rite/commit/2c7412398697f07e559b84dc0f4aca3778721b0b))
* **temporal:** date_parse for day-first and compact date notations ([3fa45b5](https://github.com/scape-agency/rite/commit/3fa45b5385b88df6aa1f3a85a3270add28939729))
* **temporal:** duration_parse takes decimal_comma and trailing_minutes ([bf4be57](https://github.com/scape-agency/rite/commit/bf4be57ba2a470d8fd5dbf46483aca7806665b0c))
* **temporal:** week start, week days, weeks from and month starts ([c89d144](https://github.com/scape-agency/rite/commit/c89d144abfe017fc2e0623b8a864baef47cac91a))
* text_find_excerpt, text_split_values, text_normalise_header, uuid_find, datetime_parse_lenient and format_percent_plain ([8e4710c](https://github.com/scape-agency/rite/commit/8e4710ccad272d779dfc512331eccea01e75aa3b))
* **text:** redact_secrets masks secret parameters, bearer tokens and literals ([f0bbd07](https://github.com/scape-agency/rite/commit/f0bbd07d36d003a092f8bf0553a8f2e1d9fe803c))
* **text:** text_fold(alnum_only=) for header matching ([1e846a5](https://github.com/scape-agency/rite/commit/1e846a5ae6061d4705cd3e8b2cb7228b016f65ae))

### 🐛 Bug Fixes

* match livery in format_percent_plain and datetime_parse_lenient ([161bbf1](https://github.com/scape-agency/rite/commit/161bbf1b4970a9864df08084145ad6f59abb700f))

### 💎 Code Style

* pass isort, black, mypy, pylint and pydocstyle on the new helpers ([5bbe2a1](https://github.com/scape-agency/rite/commit/5bbe2a131fbc67b4d12067e7df692dec93561617))
* write special characters in literals as escapes ([d0a8ec8](https://github.com/scape-agency/rite/commit/d0a8ec81633248c7990a35ef3e1636e81bda9d8b))

### 👷 CI/CD

* **docker:** test and scan the image by its metadata tag, not the git ref ([ed14604](https://github.com/scape-agency/rite/commit/ed14604319511a35f5bc75528e33ddd9e9fa4340))

## [0.7.0](https://github.com/scape-agency/rite/compare/v0.6.0...v0.7.0) (2026-12-06)

### ✨ Features

* numeric: `conversion_parse_decimal` reads an amount in either notation
  (`1.234,56` / `1,234.56`, guessed or given with `decimal_separator=`)
  into a `Decimal`: currency marks (`€`, `EUR`, configurable), spaces,
  no-break spaces and apostrophes as groupings, `(12,50)` as negative;
  `ValueError` for anything else, NaN and infinities included.
  `conversion_looks_like_number` checks the shape of such an amount (to
  tell `+12,50` from a formula like `+A1`).
* temporal: `date_parse` reads a date in one of several notations
  (`DATE_FORMATS`: `YYYY-MM-DD`, `DD-MM-YYYY`, `DD/MM/YYYY`, `DD.MM.YYYY`,
  `YYYYMMDD`; overridable with `formats=`), drops a time part after `T`
  or a space, takes `date`/`datetime` objects; `ValueError` or `default=`.
* conversion: `formats_text_decode(strict=, max_size=)`: a UTF-16/UTF-32
  byte order mark picks the codec; `strict=True` refuses NUL bytes
  (binary), invalid UTF-16 and bytes no encoding fits with
  `TextDecodeError` (a `ValueError` with a `reason`); `max_size` caps the
  input.
* temporal: `calendar_week_start` (Monday, or `first_weekday=`),
  `calendar_week_days` (the seven days from a week start),
  `calendar_weeks_from` (`count` consecutive week starts) and
  `calendar_month_starts` (first of every month between two dates).
* text: `redact_secrets` masks, for logs, the values of `name=value`
  pairs whose name holds a secret word (`SECRET_WORDS`, or `words=`),
  bearer tokens and given literal secrets (4+ characters); linear time.
* conversion: `types_to_bool` also reads the Dutch `j`, `waar` (true) and
  `onwaar` (false), and takes `true_words=` / `false_words=` to replace
  the word sets (e.g. `TRUTHY | {"x"}`).
* temporal: `duration_parse(decimal_comma=, trailing_minutes=)`: a comma
  between digits as decimal point (`"1,5"`, `"1,5h 15m"`) and bare digits
  after an hour unit as minutes (`"1h30"`, `"1h 30"`); both off by
  default.
* markup: `ical_unfold_lines` splits iCalendar/vCard text into content
  lines (CRLF, CR or LF) and joins folded continuations (space or tab).
* text: `text_fold(alnum_only=)` keeps only letters and digits (with
  `strip_accents=True`: NFKD, casefold, alphanumerics), for matching
  column headers.
* serialization: `csv_count_delimiter` picks `;`, `,` or tab (or given
  candidates) by counting them in the first line; ties go to the first
  candidate, none gives `default` (`,`).
* serialization: a new `rite.serialization.xlsx` group reads `.xlsx`
  workbooks with the standard library only: `xlsx_sheet_names`,
  `xlsx_read_rows` (a sheet by index, name or `prefix*`; stored text, or
  `typed=True` for `int`/`Decimal`/`bool`/`datetime`/`time`/`timedelta`
  by number format and 1904 date system; `formulas=True` gives
  `XlsxFormula`; streamed rows, `max_rows`, `max_columns`,
  `max_part_size`, `max_unpacked_size`, DTDs refused), `xlsx_column_index`
  and `XlsxError`.
* serialization: `csv_unneutralise` undoes `csv_neutralise` on import: an
  apostrophe before a formula character goes, any other text stays
  (`strip=True` trims afterwards).
* text: `one_line(controls=True)` turns every Unicode `C*` and `Z*`
  character (controls, zero-width and bidi marks, line and paragraph
  separators, private use, NUL) into a space before collapsing; `has_nul`
  tells whether a string or JSON-like structure holds a NUL (the check
  beside `strip_nul`).
* conversion: `types_is_number`, a `TypeGuard[int | float]` that rejects
  `bool`; `types_to_finite_float(value, what, error=)` raises (with
  `what` in the message, `ValueError` or the given class) for NaN,
  infinities and ints too large for a float instead of returning a
  default.
* filesystem: `zip_read_all` reads every file member of an untrusted zip
  (bytes, a file object or an open `ZipFile`) into `{name: bytes}`:
  `max_members`, `max_member_size` and `max_total_size` (sizes measured
  while inflating), names that are absolute, drive-lettered,
  backslashed, `.`/`..` or hold a NUL refused, repeated names refused,
  all before anything is inflated. Refusals raise `ZipReadError` (a
  `ValueError`) with a `reason`, the member `name` and `count`.
* markup: `sanitize_css` makes untrusted CSS inert (comments to a space,
  backslashes out, `@import` rules out, `url(…)` to `none`,
  `image-set(`, `expression(`, `-moz-binding`, `behavior:` and `src(`
  to `none(`, `</` to `<\/`); `css_import_targets` lists a sheet's
  `@import` targets as written (comments ignored; `limit`, `distinct`,
  `max_size`), from `rite.markup.sanitize.sanitize_css_import_targets`.
* net: `http_parse_range` reads one RFC 9110 byte range from a `Range`
  header: `(first, last)` inclusive (suffix and open ranges, the last
  byte cut to the end), `False` when unsatisfiable (416), `None` to
  ignore the header (several ranges, other units, malformed).
  `url_host_matches` checks a host against exact names and `*.domain`
  patterns (strict subdomains, a domain with at least one dot).
* system: `env_json` reads a JSON environment variable (`default` when
  unset or blank, `kind=` to require a type); errors name the variable
  but never quote its value.
* markup: `html_code_spans` escapes a text for HTML and wraps each
  `` `span` `` in `<code>`.
* temporal: `format_date_long` writes a date in words for a locale
  (`2 March 2026`, `March 2, 2026` for en-US, `2. März 2026`,
  `2026年3月2日`): month names for 15 languages (genitive in fi, pl,
  cs), patterns by full tag or language, English otherwise.
* markup: a new `rite.markup.js` group: `js_string` quotes a text as a
  JavaScript literal safe in ES3 hosts (ExtendScript) and as UTF-8
  (U+2028/U+2029 and lone surrogates escaped); `js_comment` puts a text
  on one line for a `//` comment (line terminators, C0/C1 controls and
  lone surrogates to one space).
* serialization: `xlsx_sheet_name` turns a title into a valid worksheet
  name (forbidden characters and controls out, edge apostrophes
  stripped, 31 UTF-16 units, `Sheet1` for empty or `History`);
  `xlsx_column_letter` is the inverse of `xlsx_column_index`.
* text: `text_find_excerpt` finds a quoted excerpt in a text (exact, then
  ignoring case, then with any white space between its words), skipping
  spans already `taken`; `text_split_values` splits a multi-value cell
  at `;`, `|`, line breaks and (unless `commas=False`) commas into
  trimmed, distinct parts; `text_normalise_header` turns `File Name`,
  `file_name`, `fileName` and `FILE-NAME` into `file name`.
* crypto: `uuid_find` returns the last UUID written in a text (a page
  URL or a bare id, hyphens optional).
* temporal: `datetime_parse_lenient` reads ISO 8601, Unix timestamps in
  seconds or milliseconds, and common written dates (day first where
  both fit, English month names) into an aware UTC datetime; a value
  without a time is the end of that day (23:59:59, so an expiry date
  stays valid through it), `time_of_day=` to choose another; `None` for
  empty markers (`never`, `n/a`, `0` …) and junk.
* numeric: `format_percent_plain` writes a fraction as a C-locale
  percentage (`12.5%`: dot separator, at most `places` decimals,
  trailing zeros dropped; `clamp`, `unknown`). Clamping turns NaN into
  `100%`, as `max(0, min(1, x))` does.
* serialization: `XlsxError` has a `reason` (`XlsxErrorReason`), like
  `TextDecodeError` and `ZipReadError`, so a caller can tell refusals
  apart without matching the message: `not_xlsx`, `unpacked_too_large`,
  `missing_part`, `too_large` (a part over `max_part_size`),
  `unreadable`, `encoding`, `dtd`, `bad_xml`, `no_sheet` and
  `bad_reference` (cell reference, column index, row number or shared
  string index); `invalid` when constructed without one. Messages are
  unchanged.
* markup: `xml_local_name` gives an ElementTree tag without its
  `{namespace}`, and `""` for comments and processing instructions
  (whose tag is not a string).
* markup: `js_json(value, **dumps_kwargs)` writes JSON that is safe
  inside an HTML `<script>`: `<`, `>`, `&`, U+2028, U+2029 and lone
  surrogates as `\uXXXX`.
* markup: `pdf_escape_text` escapes a text for a PDF literal string
  (`(`, `)`, `\` escaped; anything but printable ASCII becomes
  `replacement`, `?` by default), in the new `rite.markup.pdf`.
* markup: `markdown_code_span` wraps a text in a CommonMark code span
  with a fence longer than any backtick run in it, padded where it
  starts or ends with a backtick or a space; `""` for empty text.
* markup: `svg_length_px` reads an absolute SVG length (`px`, `pt`,
  `pc`, `mm`, `cm`, `in`, `q`) in CSS pixels; percentages, relative
  units, signs, zero and non-finite values (`1e999`) give `None`.
* reflection: `signature_accepts_keyword(fn, name, *, unknown=False)`
  tells whether `fn(name=...)` is accepted: a positional-or-keyword
  or keyword-only parameter of that name, or `**kwargs`; a
  positional-only one does not count. `unknown` is returned when the
  signature cannot be read. `signature_keyword_names(fn, *,
  unknown=False)` gives `(names, takes_var_keyword)`.
* reflection: `importing_is_available(name)` is `find_spec(name) is not
  None`, with `False` for a missing or non-package parent, a relative
  or empty name, a `__spec__` of `None` and non-strings.
* reflection: `attributes_get_field(obj, name, default=None)` reads
  `obj[name]` from a mapping, else `obj.<name>`.
* reflection: `inspection_qualified_name(obj)` gives
  `module.qualname`, or `repr(obj)` for objects without both.
* temporal: `timezone_assume_utc` attaches UTC to a naive datetime
  (aware ones and `None` unchanged); `timezone_to_naive_utc`
  converts an aware datetime to UTC and drops the offset (naive ones
  and `None` unchanged).
* temporal: `datetime_parse_rfc3339(value, *, to_utc=True)` reads only
  the RFC 3339 date-time (`T`/`t`, `Z`/`z` or `±HH:MM`, ASCII digits)
  and gives `None` for anything else, out-of-range fields and leap
  seconds included; fractions are cut to microseconds.
* temporal: `duration_parse_timestamp` reads `[hh:]mm:ss[.,]mmm`
  (WebVTT, SubRip) in seconds; minutes and seconds above 59 give
  `None`.
* serialization: `png_chunk(kind, body)` builds a PNG chunk (length,
  type, data, CRC) in the new `rite.serialization.png`; the type must
  be four ASCII letters.
* serialization: `json_equal` compares JSON values with booleans never
  equal to numbers, recursively (lists and tuples alike, mappings by
  key); `json_loads_strict` is `json.loads` that raises `ValueError`
  for `NaN`, `Infinity` and floats that overflow (`1e400`);
  `json_schema_type_matches(value, type, *, unknown=False)` checks a
  JSON Schema `type` (a name or a list; `bool` is not a number,
  `2.0` is an integer).
* functional: `asyncio_run_sync(awaitable)` runs an awaitable to its
  result from sync code: `asyncio.run` without a running loop, else
  a new loop on a worker thread in a copy of the caller's context;
  values that are not awaitable come back unchanged.
  `asyncio_keep_alive(task)` keeps a task referenced until it is
  done. Both in the new `rite.functional.asyncio`.
* text: `text_mask(value, visible=4, mask_char="*")` keeps the last
  characters and masks the rest (all of it for short values or
  `visible <= 0`); `strip_unprintable(value, limit=None)` drops what
  `str.isprintable` refuses, strips and cuts; `is_secret_name(key,
  words=SECRET_WORDS)` matches secret words in a name with case,
  `-` and `_` ignored; `sql_like_escape(text, escape="\\")` escapes
  `%`, `_` and the escape character for `LIKE … ESCAPE`.
* text: `text_require_identifier(name, *, label=, qualified=False)`
  returns an ASCII `[A-Za-z_][A-Za-z0-9_]*` name (optionally
  `schema.name`) or raises `ValueError`; `text_levenshtein(a, b)`
  gives the edit distance.
* system: `process_kill_group(proc, *, wait=True)` sends `SIGKILL` to
  a child's process group (falling back to the child alone) and reaps
  it; a child already reaped is not signalled, as its pid may have
  been reused. `process_prlimit_command(cmd, *, cpu_seconds=,
  file_bytes=, memory_bytes=)` puts a command behind `prlimit` on
  Linux when it is installed (unchanged elsewhere).
  `process_malloc_trim()` runs glibc's `malloc_trim(0)` and says
  whether it could.
* net: `mime_is_json` is true for `application/json` and any `+json`
  type, parameters and case ignored; `http_header_is_safe` refuses a
  CR, LF or NUL in a header name or value (text or bytes);
  `http_parse_etag` gives `(opaque, weak)` for one entity tag, with
  one quote pair removed, or `None` for empty and unbalanced tags;
  `email_parse_tag_list(value, *, remove_whitespace=False)` reads a
  DKIM or DMARC `tag=value;` list (names lower-cased, first value
  wins).
* filesystem: `filename_random(filename, folder="")` gives
  `[folder/]<uuid4 hex>[.ext]`, the extension lower-cased and kept
  only when it is 1 to 16 ASCII letters and digits.
* numeric: `geometry_polygon_signed_area` (shoelace, positive
  counter-clockwise) and `geometry_point_in_polygon` (even-odd) in
  the new `rite.numeric.geometry`; `vector_normalize` (zeros stay
  zeros, NaN/inf raise) in the new `rite.numeric.vector`.
* numeric: `coordinates_bearing(lat1, lon1, lat2, lon2)` gives the
  initial great-circle bearing in `[0, 360)`; `range_overlap(a, b)`
  the length of two intervals' intersection;
  `math_solve_linear(matrix, rhs, *, tolerance=1e-12)` solves a
  square system with partial pivoting (`None` when singular,
  relative to the largest coefficient).
* numeric: `format_decimal_plain(value, *, unknown=None)` writes a
  number without exponent or trailing zeros, exact for `int` and
  `Decimal`; non-finite values, junk and exponents beyond 4300 raise
  `ValueError` or give `unknown`.
* conversion: `types_int_to_bytes(value, length=None)` writes a
  non-negative int as big-endian bytes (minimal, or padded to
  `length`; `ValueError` otherwise); `formats_base64url_uint` is
  the JWA `Base64urlUInt` of an int.
* conversion: `types_to_tuple(x, split_strings=True)`: with
  `split_strings=False` a string, bytes or bytearray is wrapped
  whole, as `types_to_list` does by default. The default stays
  `True` (a string is split into characters, as before), so
  existing calls are unchanged; the two helpers differ in default.
* crypto: `uuid_parse(value, *, strict=True)` gives a `UUID` or
  `None`, following `uuid_is_valid` (canonical form unless
  `strict=False`); `random_password(length=16, alphabet=, *,
  required=())` draws one character from each required class and
  fills from `alphabet` with `secrets`, exactly `length` long
  (`ValueError` when the classes do not fit or one is empty).
* collections: `dict_check_keys(data, required=(), allowed=None, *,
  path="data")` raises `ValueError` for a non-mapping, a missing
  required key or (when `allowed` is given) an unknown key.

### 🐛 Bug Fixes

* `create_spooled_temporary_file` closes the new file when copying the
  source fails (a missing path leaked it).
* net: `url_is_local_path` strips only ASCII white space from the ends
  and refuses any other white space anywhere: a value ending in NEL
  (`"/ok\x85"`), a no-break space or a Unicode line separator passed
  before, as `str.strip()` removed it. `\x1c`–`\x1f` at the ends are now
  refused as control characters.
* temporal: the `calendar_weekday` doctests compare `int(...)`, so they
  pass on Python 3.12+ too, where `calendar.weekday` returns a
  `calendar.Day` member (repr `calendar.FRIDAY`); the function is
  unchanged.
* markup: `js_string` writes `<`, `>` and `&` as `\u003c`,
  `\u003e` and `\u0026`, so a literal inlined in an HTML
  `<script>` block cannot end it (`"</script>"`) or open a comment
  (`"<!--"`); the value read back is unchanged.
* text: `text_clip` turns CRLF and a lone CR into LF before it cuts,
  so text from a `<textarea>` or Windows is stored and counted like
  typed text; other line breaks stay as they were.
* filesystem: `HEIF_BRANDS` has `mif2` (`image/heif`, generic like
  `mif1`, so a coded brand such as `avif` still wins).
* system: `process_kill_group` checks for `os.killpg` instead of catching
  the `AttributeError`, and kills only the child (`proc.kill()`) on
  Windows, which has no process groups; the POSIX-only tests are
  skipped there.

### ✅ Tests

* xlsx reader edge cases (folder and unreadable parts, UTF-16 and
  non-UTF-8 sheets, DTDs in sheets, styles without formats, ISO date and
  text cells, row shapes), unpadded lenient date-times and taken
  white-space excerpt matches: 100% line and branch coverage again; the
  gzip tests close their spooled files (no `ResourceWarning`).

### 📦 Build

* The pre-commit mypy hook runs mypy 2.4.1, as the project does (1.14.1
  refused `XMLPullParser[Element]`); `mypy.ini` drops six per-module
  sections for paths mypy never checks (they raised "unused section"
  notes); tox type-checks with mypy >= 2.4.1.

### 👷 CI/CD

* Docker: the image test and the Trivy scan use the tag metadata-action
  pushed (`0.3.1` for the tag `v0.3.1`, not `v0.3.1`).

## [0.3.1](https://github.com/scape-agency/rite/compare/v0.3.0...v0.3.1) (2026-12-05)

### 🐛 Bug Fixes

* Windows: a pipe or socket descriptor counts as a stream in
  `file_handle_size` and `mimetype_read_head_bytes`; `process_cgroup_bytes`
  refuses names with a root or drive; `path_safe_join` joins `Path` bases
  in POSIX form.
* `mimetype_sniff`: an ISO media box of exactly 256 bytes (size
  `00 00 01 00`) is sniffed by its `ftyp`/atom type, not as an ICO.

### 📦 Build

* mypy 2.4 (`mypy>=2.4.1,<3`); Dependabot no longer ignores mypy 2.

### 👷 CI/CD

* Every pre-commit hook passes on the whole repo: prettier formats the
  Markdown/YAML docs, `bin/` scripts pass black and pydocstyle.

### 📚 Documentation

* `sphinx-build -W` passes: Sphinx builds only the API reference
  (`api_generated/`, regenerated with `sphinx-apidoc -f -e` for the 0.3.0
  modules), package pages skip `__all__` re-exports, `Attributes:` render
  as fields; the version comes from the package.
* Docstrings: Google-style sections without NumPy dash rules, module title
  underlines match their titles, broken reST fixed (singleton, servers,
  `rite.net`, `http_parse_headers`, `predicates_negate`).
* `doc/examples.md` rewritten against the real API; every block runs and
  its `# ->` results come from running it. Stale names fixed in
  `doc/index.md`, `doc/getting-started.md` and `doc/api/*.md`;
  `doc/api/temporal.md` rebuilt.

## [0.3.0](https://github.com/scape-agency/rite/compare/v0.2.4...v0.3.0) (2026-12-04)

### 💥 Breaking Changes

* Remove duplicate functions; one canonical name each:
  `rite.text.clean` → `one_line`; `rite.text.text_is_email` →
  `rite.net.validation.validation_is_email`; `rite.markup.html_clean` →
  `html_to_text`; `rite.markup.html_strip_tags` → `html_remove_elements`;
  `rite.markup.entities_decode` → `html_unescape`;
  `rite.markup.sanitize_filename` → `rite.filesystem.filename_sanitize`;
  `to_bool`, `to_number`, `to_percentage` → `types_to_*`;
  `rite.numeric.clamp` → `math_clamp`; `float_to_degree_minute(_second)` →
  `coordinates_to_degree_minute(_second)`; `value_to_decimal` →
  `conversion_to_decimal`; `datetime_to_iso` → `format_iso8601`;
  `convert_string_to_bool/int/float/decimal/datetime` → `types_to_bool`,
  `types_to_int`, `types_to_float`, `conversion_to_decimal`,
  `datetime_parse_iso`; `types_to_bytes` → `rite.conversion.to_bytes`;
  `formats_json_encode` → `json_dumps` / `json_canonical`;
  `mimetype_guess_from_path` → `rite.net.mime.mime_guess_type`;
  `ErrorHandler`, `Logger`, `run_command`, `get_escaped_command_arg` and
  `rite.system.path.path_exists/path_is_dir/path_is_file` removed (use
  `rite.diagnostics.logging`, `process_run`, `shell_escape`,
  `rite.filesystem`); `hash_sha256_hmac` / `hash_sha512_hmac` →
  `hash_hmac`; `is_valid_uuid` → `uuid_is_valid`.
* Remove the gzip and spooled-file settings classes; pass `max_size`,
  `tmp_dir`, `chunk_size` and `max_output_size` as keyword arguments.
* Security helpers now fail closed: `sanitize_html` is an allowlist parser
  (second argument `tags`), `sanitize_url` allows http, https and mailto
  and refuses relative URLs unless `allow_relative=True`,
  `markdown_to_html` escapes raw HTML, `path_safe_join` keeps the leading
  `/` and refuses any `..` escape, `path_secure` keeps subfolders,
  `request_get`/`request_post` only open http(s), cap the body at 10 MiB,
  keep `HTTPError` and ignore environment proxies unless
  `use_proxies=True`.
* Behaviour changes: `slugify` folds Latin letters (ß → ss) and treats `_`
  as a separator, `unique_slug` numbers from 2, case functions split
  acronyms, `http_status_code` returns `None` for unknown codes,
  `url_parse_query` keeps blank values, `mime_parse` lower-cases,
  `BaseHTTPServer` handlers are `do_GET`/`do_POST` and bind to 127.0.0.1,
  `datetime_to_timestamp` reads naive times as UTC, `env_get` strips
  values, `errors_retry` defaults to `max_delay=60` and jitter,
  `importing_load_function` raises `ImportError`, `csv_write` neutralises
  formula cells, `json_dump` writes UTF-8 (`ensure_ascii=False`),
  `mimetype_sniff` returns `None` for unknown data, `debounce` is a real
  trailing debounce, `list_interleave` is round robin.

### ✨ Features

* text: `one_line`, `strip_nul`, `text_clip`, `text_excerpt`,
  `text_truncate_bytes`, `text_fold`, `text_strip_accents`, `hash_slug`,
  `split_words`; `text_truncate(word_boundary=)`,
  `text_wrap(break_long_words=, keep_paragraphs=)`, `slugify(fallback=,
  keep_underscore=, fold=, drop_symbols=)`, `unique_slug(start=,
  max_length=)`.
* markup: `html_to_text`, `html_remove_elements`, `markdown_split_title`,
  `markdown_to_text`, `sanitize_data_image`, `xml_strip_invalid`,
  `xml_parse_safe`, `svg_sanitize`, and a new `rite.markup.ical` group
  (`ical_escape_text`, `ical_unescape_text`, `ical_fold_line`,
  `ical_format_utc`, `ical_build_vtimezone`).
* filesystem: `path_confine`, `path_relative_clean`,
  `zlib_inflate_bounded`, `zip_read_member`, `GzipStream`,
  `file_handle_size`, `filename_truncate`, `filename_unique`,
  `filename_date_regex`; `filename_sanitize(ascii_only=, lowercase=,
  fallback=, suffix=)`; `mimetype_sniff` detects SVG, TIFF, WebM/MKV, M4A,
  BMP, ICO, WOFF and executables.
* conversion: `units_bytes_to_string`, `formats_base64url_encode/decode`,
  `formats_base32_encode/decode`, `formats_data_url_encode/decode`,
  `formats_text_decode`, `types_to_bounded_int/float`, `types_to_id`;
  `strict=` on the base64 and hex decoders, `finite=` on the float and
  number converters.
* serialization: `csv_neutralise`, `csv_neutralise_row`, `csv_text`,
  `csv_sniff_dialect`, `JsonEncoder`, `json_canonical`,
  `json_canonical_hash`, `json_extract`, `json_repair`, `jsonl_read`,
  `jsonl_write`; more `json_dumps`/`json_dump` options (`atomic=`).
* net: new `rite.net.ip` (`ip_parse`, `ip_strip_port`, `ip_is_public`,
  `ip_resolve_public`, `ip_in_networks`, `ip_truncate`) and
  `rite.net.email` (`email_domain`, `email_split`) groups;
  `url_with_query`, `url_has_allowed_host_and_scheme`,
  `url_is_local_path`, `url_check_outbound`, `url_hostname`,
  `url_host_within`, `request_open_public` (SSRF-safe request),
  `http_forwarded_client`, `http_parse_authorization`,
  `http_bearer_token`, `http_parse_retry_after`, `http_date_format`,
  `http_date_parse`, `http_signature_timestamped_sign/verify`,
  `http_is_retryable_status`, `http_accept_quality`, `validation_is_ipv6`,
  `mime_essence`.
* temporal: `format_iso8601_utc`, `datetime_parse_iso`, `date_parse_iso`,
  `duration_parse`, `duration_format`, `duration_format_clock`,
  `duration_format_compact`, `duration_format_minutes`,
  `calendar_easter_sunday`, business-day helpers, `calendar_add_months`,
  `calendar_month_bounds`, `calendar_doy_to_month_day`,
  `calendar_quarter`, `range_clamp_dates`, `timezone_format_offset`,
  `timezone_normalize_wall_time`, `timezone_as_utc_instant`.
* numeric: `statistics_percentile`, `statistics_weighted_mean`,
  `default=` on mean and median, and a `rite.numeric.formatting` group
  (`format_decimal`, `format_percent`, locale table).
* collections and functional: `dict_flatten`, `dict_unflatten`,
  `dict_pick`, `dict_omit`, `dict_rename_keys`, `list_compact`,
  `list_first`, `list_chunk_iter`, `list_unique(key=)`; `dict_deep_get`
  takes any Mapping, list indexes and dotted paths; caches take a default,
  hold a lock and LFU is O(1); `memoization_memoize(maxsize=)` handles
  unhashable arguments.
* crypto: `hash_new`, `hash_hmac`, `hash_compare`, `hash_verify`,
  `hash_json`, `hash_parts`, `hash_file`, `hash_unit_interval`,
  `random_string`; `errors=` on every hash function.
* diagnostics and system: `errors_backoff_delay`; `errors_retry` gains
  `max_delay`, jitter, `on_retry`, `logger` and async support; public
  `LoggingJSONFormatter`; `env_bool`, `env_int`, `env_split`,
  `env_read_dotenv`, `process_rss_mb`, `process_cgroup_bytes`,
  `process_limit_memory`; `importing_load_function(require_callable=)`.

### 🐛 Bug Fixes

* Security: `sanitize_html` kept `on*` handlers and `javascript:` links;
  `markdown_to_html` passed raw HTML through; `sanitize_url` accepted
  control characters, backslashes, `//host` and `https:host`;
  `validation_is_email` and `validation_is_url` accepted a trailing
  newline; `path_safe_join` let `..` escape an empty base; `request_get`
  opened `file://`; `SQLiteServer` built SQL from unchecked identifiers;
  `xml_format` parsed DTDs; `filename_sanitize` kept NUL and bidi
  characters; `gzip_uncompress` had no output cap.
* `BaseHTTPServer` answered every request with 501 (`do_get` instead of
  `do_GET`); `errors_retry(max_attempts=0)` raised `TypeError`; the TTL
  cache evicted the wrong key; debounce slept before every call;
  `gzip_uncompress` renamed `a.gzip.tar.gz` to `aip.tar`;
  `mimetype_sniff` reported any `\xff\xe0` data as MP3.
* Conversions: `to_bool` crashed on NaN; `"1%"` became 100; exponents and
  huge numbers were refused or overflowed; `clamp` turned NaN into the
  upper bound; coordinates between -1 and 0 lost their sign; RFC 3339
  output had no offset for naive times; locale-dependent date output.
* Logging: the JSON formatter dropped tracebacks and raised on values JSON
  cannot encode; the colour formatter leaked ANSI codes into other
  handlers; `profiling_memory` measured the wrong thing; histogram
  percentiles were off by one; metrics were not thread-safe.
* MD5 and SHA-1 use `usedforsecurity=False`; ini values with `%` work;
  CSV reads drop the BOM; `http_parse_headers` handles `\n` and repeated
  headers; `inspection_get_methods` finds builtin methods; many wrong
  doctests fixed.
* CLI: `file-hash` hashes binary files; flake8 F541 and the mypy `Any`
  return in `cli.py` fixed.
* Lint: every pre-commit hook passes on `src` and `tst` (black, isort,
  flake8, mypy, bandit 1.9.4, pydocstyle, codespell); bandit 1.7.5
  crashed on import.

### 📦 Build

* Move from Poetry to uv: PEP 621 `[project]` metadata and
  `[dependency-groups]` (dev, doc) in `pyproject.toml`, `uv.lock` replaces
  `poetry.lock`, hatchling build backend; `poetry.toml`, `setup.py` and
  `setup.cfg` removed. The wheel holds the same files as before.
* Version 0.2.6 in `pyproject.toml`, `VERSION` and the
  `src/rite/__version__.py` fallback; `bin/sync_version.py` keeps them
  equal (used by `make bump-*` and semantic-release).
* Fresh lock with the latest versions in range (takes in the open
  Dependabot updates: black 26, myst-parser 5, pymdown-extensions 11,
  tzdata 2026.6, …); tox builds its environments with tox-uv and the
  test env uses the dev group.
* Devcontainer and production Dockerfile install with a pinned uv image.

### 👷 CI/CD

* All workflows install with `astral-sh/setup-uv` and `uv sync --locked`;
  test matrices cover Python 3.11–3.14.
* One `release.yml` replaces `release.yml`, `publish.yml`,
  `semantic-release.yml` and `deploy_docs.yml`: semantic-release on
  main/dev, hand-made `v*.*.*` tags, `uv build` + `uv publish`
  (`PYPI_API_TOKEN`), docs deployed for stable releases.
* Dependabot uses the `uv` ecosystem; pre-commit checks the lock with the
  `uv-lock` hook.
* Nightly no longer fails when no test carries the `slow` marker.

### ✅ Tests

* `test_units_feet_to_meters`: no nested `pytest.approx` (pytest 9.2).

### 📚 Documentation

* README, CONTRIBUTING, docs, devcontainer README and Copilot
  instructions describe uv; `AGENTS.md` added (agents never commit as
  author/committer, uv workflow).

## [0.2.3-beta.3](https://github.com/scape-agency/rite/compare/v0.2.3-beta.2...v0.2.3-beta.3) (2025-12-28)

### 🐛 Bug Fixes

* Windows Poetry PATH and exclude CHANGELOG from prettier ([a712311](https://github.com/scape-agency/rite/commit/a7123112d0479f886abf9669a299b5d8f0ed588c))

### 👷 CI/CD

* Add poetry lock verification to workflows and pre-commit ([511b51b](https://github.com/scape-agency/rite/commit/511b51bd74c16e6dd52603223401d9ce950e00ee))

## [0.2.3-beta.2](https://github.com/scape-agency/rite/compare/v0.2.3-beta.1...v0.2.3-beta.2) (2025-12-28)

### 🐛 Bug Fixes

* Resolve CI/CD pipeline failures ([15297da](https://github.com/scape-agency/rite/commit/15297da742ea8575ebf73c78a2896886d16e174e))

## [0.2.3-beta.1](https://github.com/scape-agency/rite/compare/v0.2.3...v0.2.3-beta.1) (2025-12-28)

### 🐛 Bug Fixes

* Cross-platform compatibility for Windows CI ([c09b120](https://github.com/scape-agency/rite/commit/c09b120e1c7f7a1b69f84fa2295cda44f7b13677))

### 📦 Build

* **deps)(deps-dev:** bump the development-dependencies group with 8 updates ([df66395](https://github.com/scape-agency/rite/commit/df66395cf3379083c2b691ab4184a1a4a4b0d524))

## [0.2.3](https://github.com/scape-agency/rite/compare/v0.2.0-beta.5...v0.2.3) (2025-12-27)

### ✨ Features

-   Implement collection dict and filesystem file tests ([b4ebeeb](https://github.com/scape-agency/rite/commit/b4ebeeb307d913ad25f68cd0c51fca69ea22fadc))
-   Implement crypto UUID tests ([e93759f](https://github.com/scape-agency/rite/commit/e93759face02d9c715aee318d55a1356ed124d89))
-   Implement text slug and manipulation tests ([42fc13a](https://github.com/scape-agency/rite/commit/42fc13af9c20b745f126799105141afc0c33e218))

## [0.2.0-beta.5](https://github.com/scape-agency/rite/compare/v0.2.0-beta.4...v0.2.0-beta.5) (2025-12-27)

### ✨ Features

-   Implement INI serialization and markup entities tests ([125d341](https://github.com/scape-agency/rite/commit/125d341b44a745d861136bc0fdca9975f57d4806))

## [0.2.0-beta.4](https://github.com/scape-agency/rite/compare/v0.2.0-beta.3...v0.2.0-beta.4) (2025-12-27)

### ✨ Features

-   Implement system path and functional composition tests ([ceefef0](https://github.com/scape-agency/rite/commit/ceefef0002872831d74ea333cb75a811b00f4b0d))

## [0.2.0-beta.3](https://github.com/scape-agency/rite/compare/v0.2.0-beta.2...v0.2.0-beta.3) (2025-12-27)

### ✨ Features

-   Implement numeric conversion and JSON serialization tests ([efd6509](https://github.com/scape-agency/rite/commit/efd65096f5b8da83625ee00c5c96dfe02a8e3155))
-   Implement reflection attribute and collection list tests ([a4c4f37](https://github.com/scape-agency/rite/commit/a4c4f37f78d40195e49895c127e38f0d22d771c8))
-   Implement text converter tests (int, float, bool, binary, decimal, datetime) ([d5c1b3a](https://github.com/scape-agency/rite/commit/d5c1b3ab6cbdac17918efd7d5825ed724d384bbe))

## [0.2.0-beta.2](https://github.com/scape-agency/rite/compare/v0.2.0-beta.1...v0.2.0-beta.2) (2025-12-27)

### ✨ Features

-   Implement temporal calendar, numeric math, and text validation/search tests ([01f69c8](https://github.com/scape-agency/rite/commit/01f69c84457e817141fcacd813415716dda80074))

## [0.2.0-beta.1](https://github.com/scape-agency/rite/compare/v0.1.3-beta.1...v0.2.0-beta.1) (2025-12-27)

### ✨ Features

-   Implement conversion formats, filesystem path, text analysis, and platform tests ([912341e](https://github.com/scape-agency/rite/commit/912341ed49343510f17fa11f5388b08aad140f01))
-   Implement crypto hash tests ([c60099d](https://github.com/scape-agency/rite/commit/c60099db10ac738099703464a9a5a630b66346cf))
-   Implement crypto random and UUID tests ([d982a58](https://github.com/scape-agency/rite/commit/d982a58de5351a0bb4b995fbe4694e44f916d7a4))
-   Implement numeric rounding and system environment tests ([e65394b](https://github.com/scape-agency/rite/commit/e65394bc747e4bd9b2dad25119a385cbbb84f5eb))

### 🐛 Bug Fixes

-   Logger clear_log and test fixes ([53681d3](https://github.com/scape-agency/rite/commit/53681d35b2a52d9bebda4f017ea18bbfe3730d85))

## [0.1.3-beta.1](https://github.com/scape-agency/rite/compare/v0.1.2...v0.1.3-beta.1) (2025-12-27)

### 🐛 Bug Fixes

-   Remove broken imports and nonexistent module references ([e8770b3](https://github.com/scape-agency/rite/commit/e8770b3254a228d2533229f1686ae0f903ef8bc5))

## [0.1.2-beta.4](https://github.com/scape-agency/rite/compare/v0.1.2-beta.3...v0.1.2-beta.4) (2025-12-27)

### 🐛 Bug Fixes

-   **lint:** Fix E704 protocol method signatures with proper implementation ([ccc0a6d](https://github.com/scape-agency/rite/commit/ccc0a6ddc43b36c4baaa93ea9fd806acdc7c8eed))

## [0.1.2-beta.3](https://github.com/scape-agency/rite/compare/v0.1.2-beta.2...v0.1.2-beta.3) (2025-12-27)

### 🐛 Bug Fixes

-   **lint:** Fix E704 protocol method signatures ([a75d561](https://github.com/scape-agency/rite/commit/a75d561e9248b3b54f6298fe8247e68467f21687))

## [0.1.2-beta.2](https://github.com/scape-agency/rite/compare/v0.1.2-beta.1...v0.1.2-beta.2) (2025-12-27)

### 🐛 Bug Fixes

-   **ci:** Replace types-all with specific type stubs ([24ed8b1](https://github.com/scape-agency/rite/commit/24ed8b14846db725b72c7844b69c8c738a332024))
-   **docs:** Register myst_parser extension for Sphinx markdown support ([1c6df53](https://github.com/scape-agency/rite/commit/1c6df53d05d98fa0660a71929284908592dab3ac))
-   **lint:** Fix E704 protocol method signatures ([0fdaa79](https://github.com/scape-agency/rite/commit/0fdaa7917c9fd8a897c1e40dce20a5c4a35c6f6c))
-   **test:** Resolve Black parsing errors in test files ([6b7b91c](https://github.com/scape-agency/rite/commit/6b7b91c53b3e2f1903518db2f3697ecbbdc45549))

### 📚 Documentation

-   Document trailing newline enforcement across linting tools ([fa8b0a2](https://github.com/scape-agency/rite/commit/fa8b0a2fb3c77023849c78cc38065c501ee55c44))

## [0.1.2-beta.1](https://github.com/scape-agency/rite/compare/v0.1.1...v0.1.2-beta.1) (2025-12-27)

### 🐛 Bug Fixes

-   **lint:** Resolve flake8 E704 and C901 violations ([4811f29](https://github.com/scape-agency/rite/commit/4811f29a84cfb0f4764083543ee8b0969250ceb8))

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.7.0](https://github.com/scape-agency/rite/compare/v0.6.0...v0.7.0) (2026-12-06)

### Added

-   Comprehensive CI/CD workflow with GitHub Actions
-   Pre-commit hooks for code quality (Black, isort, flake8, mypy)
-   pytest configuration with coverage reporting
-   mypy type checking configuration
-   Enhanced .gitignore for Python projects
-   CONTRIBUTING.md with development guidelines
-   Enhanced README with usage examples

### Changed

-   Updated pyproject.toml with missing dependencies (Pillow, geojson, python-gnupg, xmltodict)
-   Fixed license classifier to match actual MIT License
-   Improved Python .gitignore entries

### Fixed

-   Fixed pkg_resources import to use importlib.metadata
-   Fixed Python 2 xrange to range in colour.py
-   Added missing colorsys import

## [0.1.2] - Previous Release

### Added

-   Initial release with core utilities
-   Time utilities (timestamp, duration, timezone)
-   String manipulation utilities
-   UUID generation and validation
-   File and directory operations
-   Cryptography utilities
-   Format conversion (JSON, CSV, GeoJSON, etc.)
