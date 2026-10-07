# US-01M4APE2: Report a missing LATEST review, a stale index stamp, and an unsigned report

> **Status:** Review
> **Delivers:** CR-01M46BEX
> **Created:** 2026-10-07
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/services/health_check.py, backend/tests/test_health_61_rules.py
> **Epic:** EP-01M4APJP
> **Points:** 3
> **Depends on:** US-01M4APFW
> **Estimated-by:** Grok 4.7; agent; v1

## User Story

**As a** reviewer
**I want** the health check to say when a project has no latest review, a stale index stamp, or an unsigned report
**So that** I do not treat that project as oriented, current and signed

## Context

`_index.md` is excluded from sync, and report JSON is not ingested until CR-01M46BKF. These three rules read the registered project directory during the health check. They do not change the sync walk, and they do not touch the empty-source guard.

## Acceptance Criteria

### AC1: Three findings, with these severities

- **Given** a project directory missing `reviews/LATEST.md`, an `_index.md` whose `Last Updated` date is older than a file that index lists, and a `reports/RPT*.md` or `reports/RPT*.json` with no sign-off
- **When** the health check runs
- **Then** it reports `MISSING_LATEST` at medium, `STALE_INDEX_STAMP` at low, and `UNSIGNED_REPORT` at medium
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest tests/test_health_61_rules.py -q
- **Verified:** yes (2026-10-07)
- **Caller:** backend/src/sdlc_lens/services/health_check.py

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-07 | sdlc-studio | Created via `new` (deterministic) |
