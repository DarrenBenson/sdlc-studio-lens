# US-01M4R0XW: Show forecast against actual from the report of record

> **Status:** Review
> **Delivers:** CR-01M46BFX
> **Created:** 2026-10-12
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/services/report_view.py, backend/src/sdlc_lens/api/routes/reports.py, backend/tests/test_reports_api.py, frontend/src/pages/Reports.tsx
> **Epic:** EP-01M4R0DC
> **Points:** 5
> **Priority:** High

## User Story

**As a** project manager
**I want** forecast against actual for points, minutes and tokens, with the ratio, tokens by model, calibration and velocity
**So that** I can see what a sprint cost and how good the estimates were without opening the repository

## Acceptance Criteria

### AC1: Sprint figures equal the report of record

- **Given** a fixture project whose signed reports are already ingested
- **When** the cost view is read
- **Then** points, minutes and tokens, each ratio, tokens by model, calibration and velocity equal that report's figures and are never recomputed
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_reports_api.py::TestCost::test_figures_equal_the_report_of_record
- **Verified:** yes (2026-10-12)
- **Caller:** frontend/src/pages/Reports.tsx

### AC2: The trend covers every signed sprint in order

- **Given** a fixture project with more than one signed sprint
- **When** the cost trend is read
- **Then** it lists every signed sprint once, in the order the reports record, and omits none
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_reports_api.py::TestCost::test_trend_covers_every_signed_sprint_in_order
- **Verified:** yes (2026-10-12)
- **Caller:** frontend/src/pages/Reports.tsx

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-12 | sdlc-studio | Created via `new` (deterministic) |
