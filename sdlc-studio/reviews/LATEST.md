# Latest state

<!-- close-status:begin -->
> **RUN-01M4R0H1 closed running.** 6 unit(s) in the batch. **The run signature is OWED and is the operator's** - `sprint sign` seals the batch in one signature.
> Stamped by `sprint close` - edit the prose below, not this block.
<!-- close-status:end -->

> **As of:** 2026-10-09 - Sprint 1 is closed and signed.

**Read first:** [RV0003](RV0003-observability-gap-analysis-against-skill-6-1.md), the gap analysis between the lens
and sdlc-studio 6.1, and the plan to make the lens an observability plane a project manager can use without a
harness.

## Where it stands

- The lens stores allow-listed reports, run records and lessons, and shows a sprint timeline plus a page per report.
- Cost, DORA, quality, lessons, portfolio, export and GitHub sign-in are still not built.
- RFC-01KXDCKH is Superseded by RFC-01M46B5Y.

## What is owed

- **Sprint 1 is closed.** RUN-01M4FSND, report RPT0002, signed by Darren Benson on 2026-10-09 (fingerprint 6bd890d9f6633ca1), outcome goal-reached. US-01M4FVPM, US-01M4FVNZ and US-01M4FVSQ are Done. CR-01M46BKF, CR-01M46B00 and CR-01M46B9P are Complete.
- Seven change requests stay Proposed: cost, DORA, quality, lessons, portfolio, export and GitHub sign-in.
- **BG-01M46XRK** stays Open and is ruled stop-ship on RPT0002. The greenlet fix is already in `backend/pyproject.toml`. It moves to Fixed once reviewed.
- **RFC-01M46B5Y** stays Draft. D1 and D2 are resolved. D3 and D4 stay open. They belong to the cost view and to sign-in.
- **Upstream:** sdlc-studio CR0609, CR0610, BG0946, BG0947, BG0948.
- **Standing hazard (RV0002):** BG-01KX8BFP's empty-source guard must stay keyed off the file manifest; CR-01M46BKF
  touches it.
