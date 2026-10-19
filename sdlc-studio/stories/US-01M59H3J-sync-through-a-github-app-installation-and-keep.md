# US-01M59H3J: Sync through a GitHub App installation and keep a legacy PAT working

> **Status:** Review
> **Delivers:** CR-01M46BZJ
> **Created:** 2026-10-19
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/services/github_app.py, backend/src/sdlc_lens/services/sync_engine.py, backend/src/sdlc_lens/db/models/project.py, backend/alembic/versions/017_add_installation_id.py, backend/tests/test_github_app_sync.py
> **Epic:** EP-01M59HDG
> **Priority:** High
> **Points:** 8

## User Story

**As a** maintainer
**I want** Sync through a GitHub App installation and keep a legacy PAT working
**So that** CR-01M46BZJ is delivered by work that can be planned and checked

## Acceptance Criteria

### AC1: An installation project syncs with no stored PAT

- **Given** a project whose installation id is set and whose access token is empty
- **When** GitHub files are collected
- **Then** the call uses the installation token
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_github_app_sync.py::TestInstallationSync
- **Verified:** yes (2026-10-19)
- **Caller:** backend/src/sdlc_lens/services/sync_engine.py

### AC2: A legacy PAT project still resolves its stored token

- **Given** a project with a stored PAT and no installation id
- **When** the sync token is resolved
- **Then** the stored PAT is returned
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_github_app_sync.py::TestLegacyPat
- **Verified:** yes (2026-10-19)
- **Caller:** backend/src/sdlc_lens/services/sync_engine.py

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-19 | sdlc-studio | Created via `new` (deterministic) |
