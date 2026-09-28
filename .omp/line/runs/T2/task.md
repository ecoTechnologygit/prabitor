# T2 — Core domain models: money, request, design, sourcing, BOM

status: queued · rework: 0 · created: 2026-09-28T01:35:47.679Z

## Spec

# Goal
Establish the typed vocabulary every later increment depends on: what the user asked for, what the design needs, what a supplier offers, and what the final bill of materials costs. Data only — no I/O, no LangChain, no business logic beyond value-object arithmetic and validation.

# Files (create)
- `src/prabitor/models/__init__.py` — re-export the public names below.
- `src/prabitor/models/money.py`
- `src/prabitor/models/request.py`
- `src/prabitor/models/design.py`
- `src/prabitor/models/sourcing.py`
- `src/prabitor/models/bom.py`
- `tests/test_models.py`

# Contract (exact names — later tasks are written against these)
`money.py`
- `Money(amount: Decimal, currency: str)` — frozen pydantic model. `Decimal` only, never float; currency is a 3-letter uppercase ISO code (validated).
- `Money.__add__`, `Money.__mul__(int)`, `Money.zero(currency)`; adding mismatched currencies raises `CurrencyMismatchError` (defined here).
- Amounts quantize to 2 decimal places on construction.

`request.py`
- `ItemRequest(description: str, quantity: int = 1, budget: Money | None = None, constraints: list[str] = [], notes: str | None = None)`; `description` non-empty, `quantity >= 1`.

`design.py`
- `ComponentSpec(id: str, name: str, purpose: str, quantity: Decimal, unit: str, attributes: dict[str, str] = {}, substitutions_allowed: bool = True)` — `quantity > 0`; `unit` is a free-form measure like "piece", "m", "kg".
- `AssemblyStep(index: int, instruction: str, component_ids: list[str] = [])`.
- `Design(summary: str, components: list[ComponentSpec], steps: list[AssemblyStep] = [])` — component ids must be unique; every `AssemblyStep.component_ids` entry must exist in `components` (validated, raises on violation).

`sourcing.py`
- `SupplierKind` enum: `ONBOARDED`, `WEB`.
- `Confidence` enum: `HIGH`, `MEDIUM`, `LOW`.
- `Availability` enum: `IN_STOCK`, `BACKORDER`, `UNKNOWN`, `OUT_OF_STOCK`.
- `SupplierRef(id: str, name: str, kind: SupplierKind)`.
- `Listing(supplier: SupplierRef, title: str, url: str, unit_price: Money, pack_quantity: Decimal = 1, min_order_quantity: Decimal = 1, shipping_cost: Money | None = None, availability: Availability, confidence: Confidence, retrieved_at: datetime)` — `url` non-empty, `pack_quantity > 0`, `min_order_quantity >= 1`, `retrieved_at` timezone-aware (validated).
- `SourcedComponent(spec_id: str, listings: list[Listing])`.

`bom.py`
- `BomLine(spec: ComponentSpec, listing: Listing, packs: int, line_total: Money)` — `packs >= 1`.
- `CostSummary(items_total: Money, shipping_total: Money, grand_total: Money)` — all three share one currency (validated).
- `BillOfMaterials(request: ItemRequest, design: Design, lines: list[BomLine], cost: CostSummary)`.

# Acceptance criteria
- All models are pydantic v2, fully annotated, frozen where they are value objects (`Money`, `SupplierRef`, `Listing`).
- `uv run pytest`, `uv run mypy`, `uv run ruff check .`, `uv run ruff format --check .` all pass.
- Tests cover observable behavior only: currency-mismatch addition raises; `Money` rounds/quantizes as specified; a `Design` with a duplicate component id raises; an `AssemblyStep` referencing an unknown component id raises; a naive `retrieved_at` is rejected; `CostSummary` with mixed currencies raises.
- No file exceeds 300 lines; no function exceeds 40 lines.

# Non-goals
- No supplier adapters, no optimizer, no graph, no CLI changes, no network code.

## Blast radius (predicted)

- src/prabitor/models/
- tests/test_models.py
