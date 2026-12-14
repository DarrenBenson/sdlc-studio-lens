# BG-01M95CBJ: CI on main is red: three backend files fail ruff format, and the e2e job cannot install Chromium on Ubuntu 26.04

> **Status:** Closed
> **Triaged-by:** Claude Opus 5.5; agent; claude-opus-5-5
> **Severity:** High
> **Points:** 1
> **Affects:** backend/src/sdlc_lens/services/report_view.py, backend/tests/test_portfolio.py, backend/tests/test_sync_61_types.py, .github/workflows/ci.yml
> **Created:** 2026-12-06
> **Created-by:** sdlc-studio file
> **Raised-by:** sdlc-studio; agent; v1
> **Raised-in-batch:** none open - raised outside a delivery batch, 2026-12-06T09:48:36Z

## Summary

The push of 2026-12-06 (1d1dd59) put fifteen October commits on main that had never run through CI. Run 47634801860 failed two jobs. backend: ruff format --check (ruff 0.15.22, the pinned range) would reformat `src/sdlc_lens/services/report_view.py`, `tests/test_portfolio.py` and `tests/test_sync_61_types.py`, so the backend tests never ran. e2e: ubuntu-latest is now Ubuntu 26.04, and npx playwright install refuses it (Playwright does not support chromium on ubuntu26.04-x64), so the suite never ran. frontend passed. The last green run on main was 2026-10-06 (2208cd2).

## Steps to Reproduce

Push main and read the CI run: gh run view 47634801860 --log-failed

## Proposed Fix

Run ruff format (0.15.x, backend/.venv) over the three files; pin the e2e job to runs-on: ubuntu-24.04, an image Playwright supports, with a comment saying why.

## Acceptance Criteria

- [ ] **AC1** ruff format --check passes over backend src/ and tests/ with the pinned ruff
  - **Verify:** cd backend && .venv/bin/ruff format --check src/ tests/
- [ ] **AC2** The e2e job runs on an image Playwright supports, and CI on main is green for backend, frontend and e2e
  - **Verify:** manual: gh run list --branch main --limit 1 shows CI success for backend, frontend and e2e

## Impact

main has no passing backend, unit-test or e2e signal for fifteen commits of delivered sprint work, and the required checks are red.

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-12-06 | sdlc-studio | Filed |
| 2026-12-14 | Claude Opus 5.5 | Closed: CI run 49186840244 on main green for backend, frontend and e2e |
