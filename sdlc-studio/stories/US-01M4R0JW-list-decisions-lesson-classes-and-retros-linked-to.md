# US-01M4R0JW: List decisions, lesson classes and retros linked to their sprint

> **Status:** Review
> **Delivers:** CR-01M46BT9
> **Created:** 2026-10-12
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/services/records.py, backend/src/sdlc_lens/services/evidence.py, frontend/src/pages/ProjectDetail.tsx, backend/tests/test_evidence.py
> **Epic:** EP-01M4R0Q7
> **Points:** 8
> **Priority:** Medium

## User Story

**As a** project manager
**I want** decisions, lesson classes and retros listed and linked to the sprint they belong to
**So that** I can see what the team decided and whether a lesson keeps recurring

## Acceptance Criteria

### AC1: Decisions and lesson classes are listed with their status

- **Given** a fixture project whose decisions and lesson classes are ingested
- **When** the lessons view is read
- **Then** every decision row and every lesson class is listed with its status or state
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_evidence.py::TestLessons::test_decisions_and_lesson_classes_are_listed
- **Verified:** yes (2026-10-12)
- **Caller:** frontend/src/pages/ProjectDetail.tsx

### AC2: A lesson class links the runs that hit it to their sprint pages

- **Given** a lesson class that records hits on named runs
- **When** that class is read
- **Then** each hitting run is shown and linked to its sprint page
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_evidence.py::TestLessons::test_lesson_class_links_hitting_runs_to_sprint_pages
- **Verified:** yes (2026-10-12)
- **Caller:** frontend/src/pages/ProjectDetail.tsx

### AC3: A retro Try item tagged with a lesson class links to that class

- **Given** a retro whose Try item is tagged with a lesson class code
- **When** the retro is read
- **Then** that item links to the lesson class
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_evidence.py::TestLessons::test_retro_try_item_links_to_its_lesson_class
- **Verified:** yes (2026-10-12)
- **Caller:** frontend/src/pages/ProjectDetail.tsx

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-12 | sdlc-studio | Created via `new` (deterministic) |
