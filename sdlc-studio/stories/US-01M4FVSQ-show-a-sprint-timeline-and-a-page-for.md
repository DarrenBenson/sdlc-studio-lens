# US-01M4FVSQ: Show a sprint timeline and a page for each report

> **Status:** Review
> **Delivers:** CR-01M46B9P
> **Created:** 2026-10-09
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** frontend/src/App.tsx, frontend/src/api/client.ts, frontend/src/pages/ProjectDetail.tsx, backend/src/sdlc_lens/main.py, backend/tests/test_reports_api.py, frontend/src/pages/Reports.test.tsx
> **Epic:** EP-01M4FV6R
> **Points:** 8
> **Depends on:** US-01M4FVPM, US-01M4FVNZ

## User Story

**As a** maintainer
**I want** Show a sprint timeline and a page for each report
**So that** CR-01M46B9P is delivered by work that can be planned and checked

## Acceptance Criteria

### AC1: Schema 1 and schema 2 dogfood reports render

- **Given** the pinned fixtures RPT0002, RPT0010 and RPT0019
- **When** each is rendered
- **Then** each has sections and no error
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_reports_api.py::TestRender::test_schema_1_and_2_fixtures_render
- **Verified:** yes (2026-10-09)
- **Caller:** frontend/src/pages/Reports.tsx

### AC2: An unknown schema renders generically

- **Given** a report whose schema is not 1 or 2
- **When** it is rendered
- **Then** its sections show under a format-not-recognised badge
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_reports_api.py::TestRender::test_unknown_schema_is_generic
- **Verified:** yes (2026-10-09)
- **Caller:** frontend/src/pages/Reports.tsx

### AC3: The fingerprint line is a content match, not an authenticity claim

- **Given** a report whose signed fingerprint equals its content fingerprint
- **When** the page is rendered
- **Then** it says the content matches the signed fingerprint, and it never says authentic
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_reports_api.py::TestRender::test_fingerprint_is_a_content_match_not_an_authenticity_claim
- **Verified:** yes (2026-10-09)
- **Caller:** frontend/src/pages/Reports.tsx

### AC4: A figure from .local is labelled private run state

- **Given** a figure whose source is under .local
- **When** the page is rendered
- **Then** it is labelled private run state, not reviewable
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_reports_api.py::TestRender::test_local_source_is_labelled_private
- **Verified:** yes (2026-10-09)
- **Caller:** frontend/src/pages/ProjectDetail.tsx

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-09 | sdlc-studio | Created via `new` (deterministic) |
