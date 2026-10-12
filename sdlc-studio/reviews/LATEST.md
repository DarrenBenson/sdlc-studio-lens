# Latest state

<!-- close-status:begin -->
> **RUN-01M4R0H1 closed running.** 6 unit(s) in the batch. **The run signature is OWED and is the operator's** - `sprint sign` seals the batch in one signature.
> Stamped by `sprint close` - edit the prose below, not this block.
<!-- close-status:end -->

> **As of:** 2026-10-12 - Sprint 2 is closed and waiting for its signature.

**Read first:** [RPT0003](../reports/RPT0003-sprint-report-run-01m4r0h1.md), the sprint report for RUN-01M4R0H1.

## Where it stands

- Maya can read a sprint's cost, flow, quality and lessons. The figures are copied from the signed report.
- Money uses a pricing snapshot when the report has one, otherwise a price table stored beside the database, and is always labelled an estimate.
- Portfolio, export and GitHub sign-in are still not built.
- RFC-01KXDCKH is Superseded by RFC-01M46B5Y. D3 is resolved. D4 stays open.

## What is owed

- **Sprint 2 is closed and unsigned.** RUN-01M4R0H1, report RPT0003, fingerprint b9db9e4a115440a1, goal judged achieved. The signature is the operator's: `sprint sign --report RPT0003 --principal "<you>"`.
- The close recorded one gap: BG-01M46XRK AC1 is ticked while `backend/pyproject.toml` was already changed before this run's base. The greenlet import and the backend suite passed. It moves to Fixed when the run is signed.
- Sign-in, portfolio and export stay Proposed. CR-01M4G3V7 stays inbox and is ruled not-stop-ship.
- **RFC-01M46B5Y** stays Draft. D4 (admins by login or by org team) stays open with sign-in.
- **Upstream:** sdlc-studio CR0609, CR0610, BG0946, BG0947, BG0948.
- **Standing hazard (RV0002):** BG-01KX8BFP's empty-source guard must stay keyed off the file manifest.
