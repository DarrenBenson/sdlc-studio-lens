# EP-01M4APJP: Read a skill 6.1 workspace from one vocabulary

> **Status:** Draft
> **Derived Point Total:** 23
> **Parent:** CR-01M46BEX
> **Created:** 2026-10-07
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Size:** XL

## Summary

Decomposed from CR-01M46BEX. Delivers the work CR-01M46BEX requested.

## Story Breakdown

- [ ] [US-01M4APFQ: Serve one vocabulary at GET /api/v1/vocab and count the new terminal statuses](../stories/US-01M4APFQ-serve-one-vocabulary-at-get-api-v1-vocab.md)
- [ ] [US-01M4AP74: Sync issue, charter and report artefacts, including archive indexes](../stories/US-01M4AP74-sync-issue-charter-and-report-artefacts-including-archive.md)
- [ ] [US-01M4APC2: Store the 6.1 header fields, show them, and bump the parser epoch](../stories/US-01M4APC2-store-the-6-1-header-fields-show-them.md)
- [ ] [US-01M4APE2: Report a missing LATEST review, a stale index stamp, and an unsigned report](../stories/US-01M4APE2-report-a-missing-latest-review-a-stale-index.md)
- [ ] [US-01M4APDJ: Take badge, list, detail and tree vocabulary from GET /api/v1/vocab](../stories/US-01M4APDJ-take-badge-list-detail-and-tree-vocabulary-from.md)

## Acceptance Criteria (Epic Level)

- [ ] A fixture workspace copied from a 6.1 project syncs with every artefact typed correctly (no `other`), including IS, SC and RPT files and rows under `archive/<release>/`
- [ ] Epic `Superseded`, story `Won't Implement` and charter `Spent` count as terminal in the completion figure, shown by a stats test
- [ ] The four frontend vocabulary copies are removed and the UI reads `/api/v1/vocab`; a test fails if a status in the backend vocabulary has no badge colour
- [ ] `Size`, `Affects`, `Estimated-by` and `Delivered-by` are stored as named fields and shown on the document view
- [ ] The parser epoch is bumped so existing projects re-parse on the next sync

> Carried from the request. Author each story's own ACs against its
> slice while grooming - these are the epic's completion bar, not any
> single story's.

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-07 | sdlc-studio | Created via `new` (deterministic) |
