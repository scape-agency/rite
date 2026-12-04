# TODO

Open work only. Finished items move to `CHANGELOG.md`.

## Release

-   [ ] After the `v0.3.0` tag: check that PyPI has rite 0.3.0, then tell
        the sturnus/study landing (rite phase 3) to lock `rite>=0.3.0`.

## Checks that fail on dev (found during the uv move, not caused by it)

-   [ ] `ci.yml` and `ci-cd.yml` run the same tests and linters twice;
        keep one.
-   [ ] CI/CD "Build Documentation" (`sphinx-build -W`): docstring
        warnings (e.g. `rite.diagnostics.error_handler` retry_operation
        section underline, duplicate object descriptions between `api/` and
        `api_generated/`, a broken code block in `doc/api/temporal.md`).
-   [ ] Docker "Security Scan": the Trivy SARIF upload needs
        `permissions: security-events: write` (fails on every run since
        2026-04).

## Dependencies held at the current major

-   [ ] isort 9, mypy 2, sphinx 9, pymdown-extensions 12 are out; the
        ranges in `pyproject.toml` stop below them.
