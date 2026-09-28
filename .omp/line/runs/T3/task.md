# T3 — Supplier adapter protocol, registry, and errors

status: queued · rework: 0 · created: 2026-09-28T01:36:01.721Z

## Spec

# Goal
Define the one seam every supply source plugs into: onboarded provider APIs and web-search results both become `Listing` objects through the same protocol. Adding a supplier later must be one new file plus one registration — no edits to the graph, optimizer, or CLI.

# Depends on
T2 (core domain models) must be merged first. Import `Listing`, `SupplierRef`, `SupplierKind`, `Confidence` from `prabitor.models`.

# Files (create)
- `src/prabitor/suppliers/__init__.py`
- `src/prabitor/suppliers/base.py` — `SearchQuery`, `SupplierAdapter` protocol, error types.
- `src/prabitor/suppliers/registry.py` — `SupplierRegistry`.
- `tests/test_suppliers.py`

# Contract (exact names)
`base.py`
- `SearchQuery(text: str, attributes: dict[str, str] = {}, quantity: Decimal = 1, unit: str | None = None, max_results: int = 10)` — pydantic model; `text` non-empty, `max_results` between 1 and a module constant `MAX_RESULTS_LIMIT = 50`.
- `SupplierAdapter` — `typing.Protocol`, runtime-checkable:
  - property `supplier: SupplierRef`
  - `async def search(self, query: SearchQuery) -> list[Listing]`
- `SupplierError(Exception)` base; `SupplierUnavailableError(SupplierError)` (transport/auth/rate limit — retryable); `SupplierResponseError(SupplierError)` (payload could not be mapped to a `Listing`). Each error carries the supplier id.

`registry.py`
- `SupplierRegistry` with `register(adapter: SupplierAdapter) -> None`, `get(supplier_id: str) -> SupplierAdapter`, `adapters(kind: SupplierKind | None = None) -> list[SupplierAdapter]`, `__contains__`.
- Registering a duplicate supplier id raises `DuplicateSupplierError(SupplierError)`; `get` on an unknown id raises `UnknownSupplierError(SupplierError)`.
- `adapters()` returns registration order; filtering by kind preserves it.
- Provide a module-level `default_registry()` returning the process-wide registry; construction of `SupplierRegistry` stays public so tests build their own.

# Acceptance criteria
- No network code, no concrete provider, no HTTP client in this task.
- Tests use a small in-test fake adapter (defined in `tests/test_suppliers.py`, not shipped) and cover: duplicate registration raises; unknown id raises; `adapters(kind=...)` filters and preserves order; a fake adapter satisfies `isinstance(..., SupplierAdapter)`; `SearchQuery` rejects empty text and `max_results` above the limit.
- `uv run pytest`, `uv run mypy`, `uv run ruff check .`, `uv run ruff format --check .` all pass.
- `base.py` and `registry.py` each stay well under 300 lines; functions ≤40 lines.

# Non-goals
- No web-search adapter, no provider onboarding flow, no caching, no rate limiting.

## Blast radius (predicted)

- src/prabitor/suppliers/
- tests/test_suppliers.py
