# AGENTS.md

Instructions for AI coding agents (Claude, Copilot, …) working in this
repository.

## Commits and pushes

-   Never commit or push with an AI agent as author or committer. Commits
    use the maintainer's own git identity (`user.name` / `user.email`
    from their git config); do not override it with `-c user.*`,
    `--author`, or `GIT_AUTHOR_*` / `GIT_COMMITTER_*` variables.
-   Do not add AI attribution to commits: no `Co-Authored-By:` trailer
    for an agent, no "Generated with …" line.
-   Work on `dev`; `main` only receives releases.

## Tooling

-   The project uses [uv](https://docs.astral.sh/uv/), not Poetry.
    -   Install: `uv sync` (dev and doc groups are installed by default).
    -   Run tools: `uv run pytest`, `uv run mypy src/`, …, or the `make`
        targets.
    -   Change dependencies: `uv add` / `uv remove` (`--group dev` or
        `--group doc` for tooling); commit `uv.lock` with `pyproject.toml`.
    -   Build: `uv build` (hatchling backend).
-   Supported Python: 3.11 and newer.
-   The version lives in `pyproject.toml`, `VERSION` and the fallback in
    `src/rite/__version__.py`; keep all three equal (`make bump-patch`
    etc. update them).

## Repository notes

-   Open work goes in `TODO.md`; finished items move to `CHANGELOG.md`.
