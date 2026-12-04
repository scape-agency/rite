# TODO

Open work only. Finished items move to `CHANGELOG.md`.

## Poetry → uv (version 0.2.6)

- [ ] `pyproject.toml` to PEP 621 `[project]` + `[dependency-groups]`
      (dev, doc), `requires-python = ">=3.11"`, hatchling backend,
      version 0.2.6; drop `poetry.toml`, `setup.py`, `setup.cfg`.
- [ ] `uv.lock` replaces `poetry.lock` (fresh lock, takes in the open
      Dependabot pip updates); `.gitignore` stops ignoring the lock.
- [ ] One version source: `pyproject.toml`, `VERSION`,
      `src/rite/__version__.py` fallback all 0.2.6; semantic-release
      `prepareCmd` uses `uv version`.
- [ ] `Makefile`, `Makefile.dev`: `poetry …` → `uv …`; docs target
      uses `doc/`.
- [ ] Workflows on `astral-sh/setup-uv` (`uv sync --locked`); Python
      matrix 3.11–3.14; drop the Windows Poetry PATH steps.
- [ ] Consolidate `release.yml`, `publish.yml`, `semantic-release.yml`
      into one release workflow.
- [ ] Dependabot `pip` → `uv`; pre-commit `poetry-check` → `uv-lock`.
- [ ] Devcontainer (Dockerfiles, compose, `bin/post-create.sh`) on uv.
- [ ] tox through `tox-uv`.
- [ ] Docs, README, CONTRIBUTING, `.github/copilot-instructions.md`,
      `bin/verify_tools.py`, `.vscode` on uv.
- [ ] Check: tests, lint, mypy, bandit, `uv build` wheel/sdist contents
      against the Poetry build, `rite --version` from a clean install.
- [ ] Close the Dependabot pip PRs the new lock covers.
