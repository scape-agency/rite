# TODO

Open work only. Finished items move to `CHANGELOG.md`.

## Release

- [ ] Tag `v0.2.6` (pyproject, VERSION and `__version__` are at 0.2.6);
      the tag runs `release.yml`: build, GitHub release, PyPI, docs.

## Checks that fail on dev (found during the uv move, not caused by it)

- [ ] black: 169 files would be reformatted (also with black 25.12).
- [ ] flake8: 3× F541 (f-string without placeholders) in
      `src/rite/cli.py` lines 145, 146, 165.
- [ ] mypy: `src/rite/cli.py:270` returns Any from a typed function.
- [ ] `ci.yml` and `ci-cd.yml` run the same tests and linters twice;
      keep one.

## Dependencies held at the current major

- [ ] isort 9, mypy 2, sphinx 9, pymdown-extensions 12 are out; the
      ranges in `pyproject.toml` stop below them.
