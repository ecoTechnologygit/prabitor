# prabitor

Describe an item. Prabitor decomposes it into a buildable design, sources every
component from real suppliers, and gives you an orderable bill of materials with
assembly steps — optimized for the lowest total cost you actually pay.

It does not look for the finished product. It finds the materials to build it.

## Status

Early. The package skeleton, CLI entry point, and quality gates are in place;
the sourcing agent is built increment by increment through the assembly line
(`.omp/line/`).

## Development

```sh
uv sync                 # create .venv and install deps
uv run prabitor version # smoke check
uv run pytest           # tests
uv run ruff check .     # lint
uv run mypy             # types
```

## Layout

```
src/prabitor/
  cli.py        CLI entry point
tests/          pytest suite
.omp/line/      assembly-line queue, gates, and shared build context
```
