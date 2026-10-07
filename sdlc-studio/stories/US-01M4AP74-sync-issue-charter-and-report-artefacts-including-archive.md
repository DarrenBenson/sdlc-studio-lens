# US-01M4AP74: Sync issue, charter and report artefacts, including archive indexes

> **Status:** Review
> **Delivers:** CR-01M46BEX
> **Created:** 2026-10-07
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/services/parser.py, backend/src/sdlc_lens/utils/inference.py, backend/src/sdlc_lens/services/sync_engine.py, backend/tests/test_sync_61_types.py
> **Epic:** EP-01M4APJP
> **Points:** 5
> **Depends on:** US-01M4APFW
> **Estimated-by:** Grok 4.7; agent; v1

## User Story

**As a** reviewer opening a skill 6.1 project
**I want** issue, charter and report files, including rows under `archive/<release>/`, to sync as those types
**So that** a 6.1 workspace does not show them as `other` or drop them

## Acceptance Criteria

### AC1: A 6.1 fixture syncs with no `other` type

- **Given** a fixture workspace containing an issue (IS), a charter (SC), a report (RPT) and an index row under `archive/<release>/`
- **When** the project is synced
- **Then** each of those artefacts is stored under its own type and none is stored as `other`
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest tests/test_sync_61_types.py -q
- **Verified:** yes (2026-10-07)
- **Caller:** backend/src/sdlc_lens/services/sync_engine.py

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-07 | sdlc-studio | Created via `new` (deterministic) |
