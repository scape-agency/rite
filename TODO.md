# TODO

Open work only. Finished items move to `CHANGELOG.md`.

## Release

-   [ ] After the `v0.3.0` tag: check that PyPI has rite 0.3.0, then tell
        the sturnus/study landing (rite phase 3) to lock `rite>=0.3.0`.

## Checks that fail on dev (found during the uv move, not caused by it)

-   [ ] CI/CD "Build Documentation" (`sphinx-build -W`): docstring
        warnings (e.g. duplicate object descriptions between `api/` and
        `api_generated/`, a broken code block in `doc/api/temporal.md`).

## Dependencies held at the current major

-   [ ] mypy 2: `src/rite` is clean under mypy 2.4 since 0.3.0; widen
        the range in `pyproject.toml` and drop the Dependabot ignore.
