# Vision — north star

Owner-set long-term definition of what this project should become. The improvement
scout evaluates the repo against this file and files `vision` findings for the
largest gaps; without it the scout only does code hygiene.

## North star

A user describes an object they want. Instead of searching for that finished
object, the agent decomposes the description into a buildable design and sources
the raw materials and components for it from real suppliers — each one real,
priced, in stock, and individually orderable. The output is a bill of materials
plus assembly steps the user can actually buy and build. Built on LangChain,
grown slowly: every increment leaves the codebase readable and every behavior
findable by filename.

## Pillars (ranked)

1. **Money saved for the user.** The score that matters is total landed cost of
   the build versus buying the item finished: unit price × needed quantity, pack
   and MOQ rounding, shipping, tax, and waste. Every design and sourcing decision
   is judged by that number, and the savings are shown to the user explicitly.
2. **Sourcing truth.** Every sourced line item is a real purchasable listing with
   supplier, live price, availability, and link. A hallucinated part is a P0 bug;
   sourcing answers must be traceable to a retrieved source, never to model recall.
3. **Two-sided supply.** Providers onboard their own catalogs through a supplier
   API adapter, and the open web is searched for everything not yet onboarded.
   Both feed the same comparison; onboarded API listings carry higher confidence,
   search-derived listings are marked as such and must be verified before ordering.
4. **Design → BOM quality.** A vague request becomes a physically coherent parts
   list: quantities, dimensions, materials, fasteners, compatibility, and the
   assembly order. Missing or under-specified requirements are surfaced as
   questions, not silently guessed.
5. **Readable, trackable code.** Small single-responsibility modules, explicit
   LangChain/LangGraph nodes and tools with named boundaries, no god-files. A
   stranger locates any behavior from the file tree in under a minute. Limits from
   CODE_STYLE.md are hard: ≤40-line functions, ≤300-line files, ≤3 nesting, ≤4 params.
6. **Pluggable scale.** New suppliers, item categories, and tools attach behind
   stable interfaces without editing the core agent loop. Adding a supplier should
   be one new adapter file plus registration — never a cross-cutting rewrite.
7. **Ordering path.** Per-supplier carts/checkout with total cost, lead time, and
   shipping visible before the user commits. Purchases are always user-confirmed.

## Non-goals

- Finding the finished product for sale. That is ordinary shopping and is the
  thing this project explicitly refuses to do.
- Holding inventory, reselling, or becoming merchant of record.
- Autonomous spending. No order is placed without an explicit user confirmation step.
- Fabrication services (CNC, 3D-print farms, machine shops) in early versions.
- Big-bang scaffolding. Features land in small, gated, reviewable increments.
