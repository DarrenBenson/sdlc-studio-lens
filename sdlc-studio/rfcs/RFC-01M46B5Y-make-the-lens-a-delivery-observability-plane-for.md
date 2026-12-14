# RFC-01M46B5Y: Make the lens a delivery-observability plane for project managers

> **Status:** Draft
> **Triaged-by:** Darren Benson; human; v1
> **Created:** 2026-10-05
> **Created-by:** sdlc-studio new
> **Raised-by:** Claude Opus 5.5; agent; v1
> **Affects:** backend/src/sdlc_lens/, frontend/src/
> **Size:** M
> **Supersedes:** RFC-01KXDCKH, RFC-01KXRCYN
> **Related:** CR-01KXCAHV (the sync contract); upstream sdlc-studio RFC-0047 (the versioned artefact schema contract)

## Summary

Decide how the lens reads sdlc-studio's delivery evidence and who may see it. Supersedes RFC-01KXDCKH, whose premise (that `.local/` is committed and `verify-report.json` can be relied on) does not hold for a reader without a harness. Evidence available in git: `reports/RPT*.json` (report of record, schema 1 and 2), `reports/runs/RUN-*.json`, `retros/` (incl. VELOCITY.md and evidence/*.jsonl), `reviews/critic-verdicts.md`, `decisions.md`, `lessons.jsonl`, `deploy-log.md`, and each criterion's `Verify:`/`Verified:` lines. Full analysis in RV0003 (the observability gap analysis). Depends on: CR-01M46BQ8.

## Design Options

- **Ingest the committed record (recommended): store reports and run records raw, read them through one adapter per (kind, schema), aggregate across sprints only, never compute a competing figure, never read `.local/`**
- **Re-derive every metric in the lens from the markdown: impossible for DORA (needs git history), tokens and minutes (need `.local/`), and produces numbers that can contradict the signed report**
- **Wait for an upstream export API before building anything: blocks the PM goal on work in another repo**

## Recommendation

Ingest the committed record. One `IngestPolicy` shared by the local, tarball and Trees fetch paths admits an explicit allow-list (`reports/RPT*.json`, `reports/runs/RUN-*.json`, `lessons.jsonl`, optionally `retros/evidence/*.jsonl`); no generic `*.json`, no dot-dirs, no symlinks; caps of 1 MiB per JSON, 5 MiB / 50k lines per JSONL and 50 MiB per project, each breach surfaced on the sync status. Unknown schemas sync and render generically under a 'format not recognised' badge. A figure whose source is under `.local/` is labelled 'private run state, not reviewable'. Money: an admin-maintained price table, labelled an estimate, until reports carry a pricing snapshot upstream. Access: sign in with GitHub through a GitHub App - a viewer sees the projects whose repo their account can read, admins are named by login, sync runs on the app installation token and the stored PATs are retired.

## Schema contract (folded in from RFC-01KXRCYN)

The "one adapter per (kind, schema)" rule above extends to the markdown artefacts, not only the JSON reports. The lens currently parses headers from vendored field knowledge (`_STANDARD_FIELDS`, a hand-kept relationship map, its own health rules) and has fallen behind upstream. Upstream sdlc-studio RFC-0047 declares the artefact format a versioned public contract: a self-describing `reference-schema.md`, a schema version stamp, and a compatibility policy (additive = minor, breaking = major with a migrate path).

- **Pin and parse the contract.** Detect each project's schema version at sync time, declare the range the lens supports, and show drift as a project banner ("schema v4; lens supports v3"), never as a parse failure. This is the same 'format not recognised' treatment the reports get. Unknown fields keep landing in `metadata_json`.
- **Display health, never define it.** Retire the lens's own completeness/consistency/integrity scoring in favour of upstream conformance output (`validate.py`, `reconcile.py detect`). A green lens over a workspace the upstream gate fails is the instrument disagreement this RFC exists to prevent - the same reason the lens never computes a competing figure for a signed report. The health page keeps only lens-only concerns: sync freshness and ingest coverage.
- **Consumer contract page.** Document which upstream guarantees the lens relies on (version stamp, header grammar, status vocabulary) and which behaviours are deliberate (read-only always, dot-dirs skipped, `_index.md` ignored as derived output, unknown fields preserved). That page makes the lens the reference consumer for anything else that reads sdlc-studio workspaces.

Sequencing: schema-version detection first (it is the enabler for both the evidence adapters and the health change), upstream health second.

## Open Decisions

| # | Decision | Status |
| --- | --- | --- |
| D1 | Ingest `retros/evidence/*.jsonl` at all, given the run records and reports already carry per-unit actuals and forecasts? Proposed: optional per-project toggle, off by default | Resolved: Optional per project, off by default; this sprint does not ingest retros/evidence jsonl |
| D2 | When a run has more than one report (RPT0004 was superseded the same day by RPT0005), show the latest per run with the others as history? | Resolved: Show the latest report per run and keep earlier reports for that run as history |
| D3 | Keep the lens price table once reports carry a pricing snapshot, or use the snapshot alone for reports that have one? | Resolved: A report that carries a pricing snapshot uses that snapshot; otherwise the admin price table. Money is always labelled an estimate. |
| D4 | Admins by login list only, or also by GitHub org team membership? | Resolved: Admins are named by login list only. Org team membership does not grant admin. |
| D5 | Supported schema versions: latest only, or latest plus one prior major? (from RFC-01KXRCYN D1) | Open |
| D6 | How the lens gets upstream health: run the scripts against synced trees, or ingest committed conformance output when a project publishes it? The ingest model above favours the second. (from RFC-01KXRCYN D2) | Open |

## Acceptance Criteria

- **The RFC records the decisions on evidence source, storage model, money and access, and is Accepted**
- **It spawns or links the CRs that implement it**
- **RFC-01KXDCKH is Superseded with a pointer to this RFC**
- **RFC-01KXRCYN is Superseded with a pointer to this RFC, and D5/D6 are resolved before Accepted**

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-05 | Claude Opus 5.5 | Created via `new` (deterministic) |
| 2026-10-09 | rfc resolve (operator decision) | resolve: D1 - Optional per project, off by default; this sprint does not ingest retros/evidence jsonl |
| 2026-10-09 | rfc resolve (operator decision) | resolve: D2 - Show the latest report per run and keep earlier reports for that run as history |
| 2026-10-12 | rfc resolve (operator decision) | resolve: D3 - A report that carries a pricing snapshot uses that snapshot; otherwise the admin price table. Money is always labelled an estimate. |
| 2026-10-18 | rfc resolve (operator decision) | resolve: D4 - Admins are named by login list only. Org team membership does not grant admin. |
| 2026-12-13 | Claude Opus 5.5 (operator decision) | Fold in RFC-01KXRCYN: schema contract section, D5, D6 |
