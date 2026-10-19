# Latest state

<!-- close-status:begin -->
> **RUN-01M586XB closed running.** 9 unit(s) in the batch. **The run signature is OWED and is the operator's** - `sprint sign` seals the batch in one signature.
> Stamped by `sprint close` - edit the prose below, not this block.
<!-- close-status:end -->

> **As of:** 2026-10-19 - RUN-01M586XB is closed and waiting for its signature.

**Read first:** [RPT0004](../reports/RPT0004-sprint-report-run-01m586xb.md), the sprint report for RUN-01M586XB. It is not signed yet.

## Where it stands

- Maya can read a sprint's cost, flow, quality and lessons. The figures are copied from the signed report.
- Money uses a pricing snapshot when the report has one, otherwise a price table stored beside the database, and is always labelled an estimate.
- A viewer can sign in with GitHub. The dashboard is a portfolio, and the report and portfolio can be printed or exported. The signature on RPT0004 is still owed.
- RFC-01KXDCKH is Superseded by RFC-01M46B5Y. D1 to D4 are resolved. The RFC stays Draft.

## What is owed

- **Sprint 2 is signed.** RUN-01M4R0H1, report RPT0003, signed by Darren Benson on 2026-10-18 (fingerprint b9db9e4a115440a1), outcome goal-reached. The five stories are Done. CR-01M46BFX, CR-01M46BPJ, CR-01M46B04 and CR-01M46BT9 are Complete. BG-01M46XRK is Fixed.
- The close gap remains on the record: BG-01M46XRK's criterion was ticked while `backend/pyproject.toml` had already changed before the run's base. The greenlet import and the backend suite passed.
- **RUN-01M586XB** is closed, outcome not sealed. Report RPT0004, fingerprint 1cdfeefd9061e878, goal judged achieved. Nine stories, 48 points, independently approved. The run is 9 units against a standing appetite of 8, and the wall clock includes the overnight gap before the build. Sign with `sprint.py sign --report RPT0004 --principal "<the operator>"`. The author of the stories cannot sign.
- CR-01M46BZJ, CR-01M46BC2 and CR-01M46B36 are In Progress, decomposed into those stories. CR-01M4G3V7 stays inbox and is ruled not-stop-ship.
- **RFC-01M46B5Y** stays Draft. D4 is resolved: admins are named by login list only. Org team membership does not grant admin.
- **Upstream:** sdlc-studio CR0609, CR0610, BG0946, BG0947, BG0948.
- **Standing hazard (RV0002):** BG-01KX8BFP's empty-source guard must stay keyed off the file manifest; CR-01M46BKF
  touches it.
