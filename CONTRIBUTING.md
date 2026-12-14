# Contributing

Bug reports and pull requests are welcome.

## Development

The project uses [uv](https://docs.astral.sh/uv/). This creates `.venv` with
the package, the test and docs dependencies, and the lint tools:

```sh
uv sync
```

Run the same checks CI runs before opening a pull request:

```sh
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest --cov
uv run pip-audit
uv run sphinx-build -W -b html docs docs/_build/html
```

## Pull requests

Keep a pull request to one change, add a test for any bug it fixes, and add a
line under `## [Unreleased]` in `CHANGELOG.md` for anything a user would notice.
