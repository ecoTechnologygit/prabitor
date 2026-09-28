# Repo map

Entry points, key modules, where things live. Orchestrator: fill this on first run,
refresh when structure shifts. Keep under ~150 lines.

## Present today

- `pyproject.toml` — deps, ruff/mypy/pytest config, `prabitor` console script.
- `src/prabitor/__init__.py` — `__version__`.
- `src/prabitor/cli.py` — Typer app; root callback + `version` command.
- `tests/test_cli.py` — CLI smoke tests.
- `.omp/line/` — assembly line: `config.json` (gates), `context/` (this file,
  conventions, decisions, vision), `runs/` (per-task cards and evidence).

## Target layout (create directories only when a task needs them)

```
src/prabitor/
  cli.py              Typer commands; formatting/presentation only
  config.py           Settings (pydantic-settings, env-driven: API keys, model)
  models/
    request.py        ItemRequest: description, constraints, budget, quantities
    design.py         Design, ComponentSpec (what a part must be, not who sells it)
    sourcing.py       Listing (real offer), SourcedComponent, Supplier metadata
    bom.py            BillOfMaterials, CostSummary, AssemblyStep
  graph/
    state.py          AgentState passed between LangGraph nodes
    build.py          Graph assembly and compilation
    nodes/            clarify · decompose · source · optimize · present
  suppliers/
    base.py           SupplierAdapter protocol, SearchQuery, adapter errors
    registry.py       Registration + lookup of available adapters
    web_search.py     Search-backed adapter (lower-confidence listings)
    providers/        One file per onboarded provider API
  pricing/
    optimizer.py      Lowest total landed cost across baskets (packs, MOQ, shipping)
tests/
  fixtures/           Recorded supplier payloads
```

## Where things go

- New supplier integration → `suppliers/providers/<name>.py` + registry entry + fixture test.
- New reasoning step → `graph/nodes/<step>.py` + wiring in `graph/build.py`.
- New user-visible command → `cli.py` only; it must call into the graph, not reimplement it.
- Cost/selection rules → `pricing/`, pure functions, no I/O.
