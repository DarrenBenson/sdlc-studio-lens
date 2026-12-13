# RFC-01KXRCYN: Adopt the upstream versioned artefact schema contract and become its reference consumer

> **Status:** Superseded
> **Supersession Note:** Superseded 2026-12-13 by operator decision, before this RFC was triaged. RFC-01M46B5Y already reads every artefact through one adapter per (kind, schema) and never computes a competing figure; this RFC is the same principle applied to the markdown headers and health rules. Its recommendation (pin and parse the upstream contract, display upstream health rather than define it, a consumer contract page) is now the "Schema contract" section of RFC-01M46B5Y, and its open decisions D1/D2 are D5/D6 there. Its D3 (whether the evidence-viewer fields ride the same parser work) is answered by the fold itself.
> **Superseded By:** RFC-01M46B5Y
> **Triaged-by:** Darren Benson; human; v1
> **Priority:** High
> **Created:** 2026-07-17
> **Created-by:** sdlc-studio new
> **Raised-by:** Darren; human; v3
> **Related:** RFC-01KXDCKH (delivery-evidence viewer - the sibling gap this complements), CR-01KXCAHV (the sync contract this formalises); upstream sdlc-studio RFC-0047 (the contract this consumes)

## Summary

The lens parses the artefact tree from its own vendored field knowledge and has fallen behind the current sdlc-studio schema. Upstream is declaring the artefact format a versioned public contract (sdlc-studio RFC-0047); the lens should parse against that contract, pin and surface a schema version per project, and stop reimplementing health rules that upstream already owns. Its read-only sync/parse/index pattern then becomes the documented reference implementation for any downstream consumer.

## Context

The lens works by vendoring its own knowledge of the artefact format: `_STANDARD_FIELDS` hard-codes the header fields it promotes to columns, the relationship rules are a hand-maintained per-type map, and the health check scores completeness, consistency and integrity from its own rule set. That approach had no alternative when the format was implicit - but it has three structural costs, all already visible:

1. **Schema lag.** Upstream has moved (points and sizing fields, the seats persona home, two-role review fields, sprint evidence, ULID and numbered id schemes per project) and the lens has no way to even *say* which schema version a project uses, let alone parse the differences. RFC-01KXDCKH documented the symptom in detail: `Verify:` lines, critic verdicts and batch links all fall through the vendored field list into loose text.
2. **Health-rule drift.** Upstream `validate.py` / `audit.py` / `reconcile.py` are the executable definition of workspace health. The lens's own scoring will diverge from them silently, and a green lens dashboard over a workspace the upstream gate would fail is the worst version of that - a trust-destroying disagreement between instruments.
3. **Unstated contract.** Other consumers are now planned elsewhere that will consume sdlc-studio workspaces exactly the way the lens does (read-only sync, parse, index, display). The lens's consumption path is the working reference for that pattern, but nothing documents which behaviours are contract and which are implementation accident (for example: skipping dotted directories, deriving its own indexes and ignoring `_index.md`).

Upstream RFC-0047 changes the ground: a self-describing `reference-schema.md`, a schema version stamp, and a compatibility policy (additive = minor, breaking = major with a migrate path). This RFC is the lens-side adoption.

## Design Options

- **A) Status quo.** Keep the vendored field list and chase upstream ad hoc. Cheapest today; every upstream release remains a potential silent breakage, and the schema-lag backlog keeps growing.
- **B) Pin and parse the contract.** Replace vendored field knowledge with parsing driven by the upstream published schema: per-project schema-version detection at sync time, a supported-version range declared by the lens, and visible drift surfacing in the UI ("this project is schema v4; lens supports v3" as a project-level banner rather than a parse failure). Non-conforming fields still land in `metadata_json` as today - graceful degradation, never a broken sync.
- **C) B, plus consume upstream's health judgement.** Retire the lens's own health-scoring rule set in favour of running (or importing the published results of) upstream `validate.py` / `reconcile.py detect` per project, so the lens *displays* health but never *defines* it. The lens health page becomes a renderer of upstream conformance output plus lens-only concerns (sync freshness, ingest coverage).

## Recommendation

B and C together. B is the catch-up and the future-proofing; C removes an entire class of drift permanently and is cheaper than maintaining a parallel rules engine. Sequencing: B first (schema-version detection is the enabler), C behind it.

Additionally: document the consumption pattern as a short "consumer contract" page in the lens docs - which upstream guarantees it relies on (schema version stamp, header grammar, derived indexes, status vocabulary) and which behaviours are deliberate (read-only always, dotted directories skipped, `_index.md` ignored as derived output, unknown fields preserved not dropped). That page is what makes the lens the reference consumer rather than merely the first one.

## Open Decisions

| # | Decision | Status |
| --- | --- | --- |
| D1 | Supported-version policy: track latest only, or latest plus one prior major | Open |
| D2 | How C consumes upstream tooling: execute the scripts against synced trees, or ingest committed conformance output when a project publishes it | Open |
| D3 | Whether RFC-01KXDCKH's evidence-viewer fields ride on the same schema-version work (likely yes - same parser touchpoint) | Open |

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-07-17 | sdlc-studio | Created via `new` (deterministic) |
| 2026-07-17 | sdlc-studio | Full draft: context, options, recommendation, decisions |
