# T4 — Cheapest-basket cost optimizer

status: queued · rework: 0 · created: 2026-09-28T01:36:14.868Z

## Spec

# Goal
Turn candidate listings into the cheapest buildable basket. This module is the project's top pillar in code: it decides what the user actually pays. Pure functions, no I/O, no LLM.

# Depends on
T2 (core domain models) must be merged first. Import from `prabitor.models`.

# Files (create)
- `src/prabitor/pricing/__init__.py`
- `src/prabitor/pricing/optimizer.py`
- `tests/test_pricing.py`

# Contract
- `select_cheapest_basket(design: Design, sourced: list[SourcedComponent]) -> BillOfMaterials`-shaped entry point; take the `ItemRequest` too if the BOM needs it (keep parameters ≤4 by grouping into one `BasketInput` pydantic model if needed).
- Quantity math: packs needed = ceil(required quantity / `pack_quantity`), never below `min_order_quantity`. Use `Decimal` throughout; never float.
- Total landed cost = sum(line totals) + shipping, where **shipping is charged once per supplier**, not once per line. A basket that buys three parts from one supplier must beat three single-part suppliers when shipping says so — this is the core rule and must be exercised by tests.
- Listings with `Availability.OUT_OF_STOCK` are excluded. Mixed currencies across candidate listings for one component: raise `CurrencyMismatchError` rather than guessing a conversion.
- Tie-break on equal total cost: higher `Confidence` wins, then earlier `retrieved_at`.
- A component with no usable listing raises `UnsourceableComponentError` naming the component id.
- Selection must consider supplier-level shipping interaction; a naive per-component argmin is NOT acceptable. Keep the search bounded and document the strategy in one comment explaining why it is correct/sufficient for the current candidate counts (module constant for any cap).

# Acceptance criteria
- Tests assert observable outcomes with hand-built `Listing` fixtures: pack rounding (7 needed, packs of 4 → 2 packs); MOQ enforcement; shipping consolidation picks the single-supplier basket; out-of-stock listing skipped; confidence tie-break; unsourceable component raises; mixed currency raises.
- Returned `CostSummary.grand_total` equals items + shipping exactly (`Decimal`, 2dp).
- `uv run pytest`, `uv run mypy`, `uv run ruff check .`, `uv run ruff format --check .` all pass.
- `optimizer.py` ≤300 lines, functions ≤40 lines, nesting ≤3.

# Non-goals
- No tax, no currency conversion, no supplier calls, no caching, no graph wiring.

## Blast radius (predicted)

- src/prabitor/pricing/
- tests/test_pricing.py
