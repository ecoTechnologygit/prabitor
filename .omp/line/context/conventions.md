# Conventions

Patterns builders MUST follow in this repo. Maintained by the line orchestrator.
Keep under ~150 lines; compact, don't accumulate.

## Stack

- Python 3.12/3.13, dependencies managed by `uv` (`uv sync`, `uv run <cmd>`).
  Add deps with `uv add <pkg>` (dev: `uv add --dev`); commit `uv.lock`.
- LangChain + LangGraph for orchestration, Pydantic v2 for every data shape,
  Typer for the CLI, httpx for HTTP.
- Gates (all must pass, run via the line): `uv sync --frozen`, `ruff check .`,
  `ruff format --check .`, `mypy` (strict, `src` + `tests`), `pytest`.

## Code style (binding)

- Read `/Users/nahomamanuel/.omp/agent/CODE_STYLE.md`. Hard limits: functions ≤40
  lines, files ≤300 lines, nesting ≤3, params ≤4, no nested ternaries, named
  constants for meaningful literals, no error-swallowing `except`, full-word names,
  comments explain why.
- Full type annotations everywhere; `mypy --strict` must pass with no `# type: ignore`
  unless the ignore names the error code and a one-line reason.
- Public functions get a one-line docstring saying what they return, not how.

## Architecture rules

- **Layers do not leak.** `graph/` orchestrates, `suppliers/` talks to the outside
  world, `pricing/` decides, `models/` holds data, `cli.py` formats. Never put
  network calls in a graph node or business rules in an adapter.
- **One supplier = one adapter file** in `suppliers/`, implementing the adapter
  protocol in `suppliers/base.py` and registered in `suppliers/registry.py`.
  Adding a supplier must not edit the graph, the CLI, or the optimizer.
- **No hallucinated parts.** Anything presented as purchasable must carry its
  source: supplier id, listing URL, price, currency, availability, retrieved-at
  timestamp. Model output alone is never a listing.
- **Cost is a first-class output.** Compare on total landed cost (unit price ×
  required quantity, pack/MOQ rounding, shipping, tax where known), not unit price.
- **Money is `Decimal`,** never `float`. Currency travels with every amount.
- **Live calls are injected,** never constructed inside the logic that uses them,
  so tests run offline. No network in tests; adapters are faked at the protocol.

## Testing

- Tests assert observable behavior: a request yields a BOM with these components,
  an optimizer picks the cheaper basket, an adapter maps this payload to this
  Listing. Never assert wiring, defaults, or source text.
- Record real supplier payloads as fixtures under `tests/fixtures/`; parse those
  in tests rather than mocking the parser away.
