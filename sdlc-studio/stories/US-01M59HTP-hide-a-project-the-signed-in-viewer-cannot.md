# US-01M59HTP: Hide a project the signed-in viewer cannot read

> **Status:** Review
> **Delivers:** CR-01M46BZJ
> **Created:** 2026-10-19
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/services/access.py, backend/src/sdlc_lens/api/auth.py, backend/src/sdlc_lens/api/routes/projects.py, backend/src/sdlc_lens/api/routes/search.py, backend/src/sdlc_lens/api/routes/stats.py, backend/src/sdlc_lens/api/routes/reports.py, backend/tests/test_access.py
> **Epic:** EP-01M59HDG
> **Depends on:** US-01M59HPS
> **Priority:** High
> **Points:** 8

## User Story

**As a** maintainer
**I want** Hide a project the signed-in viewer cannot read
**So that** CR-01M46BZJ is delivered by work that can be planned and checked

## Acceptance Criteria

### AC1: A viewer who cannot read the repo cannot see the project

- **Given** a signed-in viewer whose mocked GitHub token cannot read a project's repository
- **When** the project list, search, aggregate stats, and the project URL are read
- **Then** that project is absent from each of them
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_access.py::TestViewerScope
- **Verified:** yes (2026-10-19)
- **Caller:** backend/src/sdlc_lens/api/routes/projects.py

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-19 | sdlc-studio | Created via `new` (deterministic) |
