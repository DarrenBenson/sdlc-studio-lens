# US-01M59HFV: Refuse a mutation from a non-admin and never return a token

> **Status:** Review
> **Delivers:** CR-01M46BZJ
> **Created:** 2026-10-19
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/api/auth.py, backend/src/sdlc_lens/api/schemas/projects.py, backend/tests/test_auth.py
> **Epic:** EP-01M59HDG
> **Depends on:** US-01M59HPS
> **Priority:** High
> **Points:** 5

## User Story

**As a** maintainer
**I want** Refuse a mutation from a non-admin and never return a token
**So that** CR-01M46BZJ is delivered by work that can be planned and checked

## Acceptance Criteria

### AC1: A non-admin mutation is refused and no response carries the token

- **Given** a signed-in viewer who is not in the admin login list, and a stored GitHub token
- **When** they call a mutating route, and an admin reads the project back
- **Then** the mutation is refused, and the token string is absent from the response
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_auth.py::TestAdmin
- **Verified:** yes (2026-10-19)
- **Caller:** backend/src/sdlc_lens/api/routes/projects.py

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-19 | sdlc-studio | Created via `new` (deterministic) |
