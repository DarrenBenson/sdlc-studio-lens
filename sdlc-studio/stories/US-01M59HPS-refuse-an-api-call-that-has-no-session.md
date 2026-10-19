# US-01M59HPS: Refuse an API call that has no session

> **Status:** Review
> **Delivers:** CR-01M46BZJ
> **Created:** 2026-10-19
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/api/auth.py, backend/src/sdlc_lens/main.py, backend/src/sdlc_lens/config.py, backend/src/sdlc_lens/db/models/viewer_session.py, backend/alembic/versions/016_add_viewer_sessions.py, backend/tests/test_auth.py, backend/tests/conftest.py, backend/tests/test_exception_handlers.py, backend/tests/test_spa_static.py, frontend/src/pages/Login.tsx, frontend/src/App.tsx
> **Epic:** EP-01M59HDG
> **Priority:** High
> **Points:** 5

## User Story

**As a** maintainer
**I want** Refuse an API call that has no session
**So that** CR-01M46BZJ is delivered by work that can be planned and checked

## Acceptance Criteria

### AC1: An API call with no session is refused

- **Given** no session cookie
- **When** an API route other than health and login is called
- **Then** the call is refused, and health and login are not
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_auth.py::TestAnonymous
- **Verified:** yes (2026-10-19)
- **Caller:** frontend/src/pages/Login.tsx

### AC2: The GitHub callback opens a session

- **Given** a mocked GitHub token exchange and user lookup
- **When** the login callback is completed
- **Then** the next API call with that session is accepted
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_auth.py::TestLogin
- **Verified:** yes (2026-10-19)
- **Caller:** frontend/src/pages/Login.tsx

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-19 | sdlc-studio | Created via `new` (deterministic) |
