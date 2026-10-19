# US-01M59K0E: Serve the portfolio from summary rows scoped to the viewer

> **Status:** Review
> **Delivers:** CR-01M46BC2
> **Created:** 2026-10-19
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/services/portfolio.py, backend/src/sdlc_lens/services/records.py, backend/src/sdlc_lens/db/models/portfolio.py, backend/alembic/versions/018_add_portfolio_summaries.py, backend/src/sdlc_lens/api/routes/portfolio.py, backend/tests/test_portfolio.py
> **Epic:** EP-01M59KWA
> **Depends on:** US-01M59HTP
> **Priority:** Medium
> **Points:** 5

## User Story

**As a** maintainer
**I want** Serve the portfolio from summary rows scoped to the viewer
**So that** CR-01M46BC2 is delivered by work that can be planned and checked

## Acceptance Criteria

### AC1: The portfolio is scoped and does not parse record JSON

- **Given** summary rows for two projects and a record whose JSON is corrupt
- **When** a viewer who can read only one project loads the portfolio
- **Then** only that project is returned from the summary row, and the corrupt record is not parsed
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_portfolio.py::TestPortfolio::test_scoped_to_the_viewer_without_parsing_record_json
- **Verified:** yes (2026-10-19)
- **Caller:** frontend/src/pages/Dashboard.tsx

### AC2: A project with no sprint records is a tile

- **Given** a visible project with no summary of sprint records
- **When** the portfolio is loaded
- **Then** the response is a no-sprint-records tile, not an error
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_portfolio.py::TestPortfolio::test_missing_records_is_a_tile
- **Verified:** yes (2026-10-19)
- **Caller:** frontend/src/pages/Dashboard.tsx

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-19 | sdlc-studio | Created via `new` (deterministic) |
