# BG-01M95C9Z: The e2e suite is refused at setup since GitHub sign-in: global-setup creates the fixture project without signing in (401)

> **Status:** Closed
> **Triaged-by:** Darren Benson; human; operator
> **Severity:** High
> **Points:** 3
> **Affects:** e2e/global-setup.ts, e2e/playwright.config.ts, e2e/specs
> **Created:** 2026-12-06
> **Created-by:** sdlc-studio file
> **Raised-by:** sdlc-studio; agent; v1
> **Raised-in-batch:** none open - raised outside a delivery batch, 2026-12-06T09:50:57Z

## Summary

With the e2e job able to install Chromium again (BG-01M95CBJ), CI run 47635108163 reached the suite and global-setup.ts failed: POST /projects returned 401 UNAUTHENTICATED (Sign in to continue). The sign-in sprint (0b8fa6a, a1f8428) put the API behind a GitHub sign-in, but the e2e setup still calls it anonymously, and no spec runs signed in. Playwright cannot run on the dev box, so CI is the only place this shows, and those commits first reached CI on 2026-12-06.

## Steps to Reproduce

Push main; the e2e job fails in global-setup.ts at 'Failed to create fixture project: 401'. gh run view 47635108163 --log-failed

## Proposed Fix

Give the e2e run a signed-in viewer: seed a session in the scratch database global-setup migrates, set the admin login for the test backend, send the cookie on setup's API calls and hand the browser a storage state carrying it; then re-check the specs written before sign-in.

**As delivered (2026-12-14):** the session cookie is an unsigned server-side session id (`api/auth.py`), so nothing is signed. global-setup seeds a `viewer_sessions` row for `e2e-admin` after Alembic, sends its cookie on setup's API calls, and writes a Playwright storageState carrying it. The backend webServer sets `SDLC_LENS_ADMIN_LOGINS=e2e-admin`. Four specs written before sign-in were updated to the current UI: the dashboard is now the Portfolio (0b8fa6a), the story-completion ring lives on the project page, and Settings gained a "Save price table" button, so "Save" needs an exact match. Run in mcr.microsoft.com/playwright:v1.58.2-noble: 43 passed on the first attempt.

## Acceptance Criteria

- [ ] **AC1** global-setup.ts creates and syncs the fixture project as a signed-in viewer
  - **Verify:** manual: the e2e job's log shows global-setup created and synced e2e-test-project with no 401
- [ ] **AC2** The e2e job on main is green
  - **Verify:** manual: gh run list --branch main --limit 1 shows the e2e job succeeded

## Impact

The e2e suite, the only check of the UI end to end, has not run since sign-in landed; the required e2e check on main is red.

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-12-06 | sdlc-studio | Filed |
| 2026-12-14 | Claude Opus 5.5 | Closed: CI run 49186840244 on main green for backend, frontend and e2e |
