# US-01M4R0HM: Flag a Done unit whose check or review does not support it

> **Status:** Review
> **Delivers:** CR-01M46B04
> **Created:** 2026-10-12
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/services/evidence.py, backend/src/sdlc_lens/services/documents.py, frontend/src/pages/DocumentList.tsx, frontend/src/pages/DocumentView.tsx, backend/tests/test_evidence.py
> **Epic:** EP-01M4R0AV
> **Points:** 8
> **Priority:** Medium

## User Story

**As a** project manager
**I want** a Done unit flagged when a criterion was not checked or the reviewer is the author
**So that** the loudest thing on screen is a finish the evidence does not support

## Acceptance Criteria

### AC1: An unverified or failed criterion is flagged in three places

- **Given** a Done story with a criterion that is unverified or failed
- **When** its page, the sprint view and the document list are read
- **Then** each of the three flags that story, and a document-list filter returns it
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_evidence.py::TestQuality::test_unverified_done_story_is_flagged
- **Verified:** yes (2026-10-12)
- **Caller:** frontend/src/pages/DocumentList.tsx

### AC2: A review whose reviewer is the author is flagged

- **Given** a unit whose recorded reviewer equals its author
- **When** the unit is read
- **Then** the review is flagged as the same person
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_evidence.py::TestQuality::test_same_person_review_is_flagged
- **Verified:** yes (2026-10-12)
- **Caller:** frontend/src/pages/DocumentView.tsx

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-12 | sdlc-studio | Created via `new` (deterministic) |
