# US-01M4R0Z3: Show each DORA figure with its band and mapping

> **Status:** Review
> **Delivers:** CR-01M46BPJ
> **Created:** 2026-10-12
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/services/report_view.py, backend/src/sdlc_lens/api/routes/reports.py, backend/tests/test_reports_api.py, frontend/src/pages/Reports.tsx
> **Epic:** EP-01M4R09A
> **Points:** 5
> **Priority:** Medium

## User Story

**As a** project manager
**I want** each DORA figure shown with its band and the mapping the project used
**So that** I do not compare two projects as if they counted deploys the same way

## Acceptance Criteria

### AC1: Each DORA figure carries its band and mapping, and not measured is not zero

- **Given** a fixture report whose DORA section has a measured figure and a not-measured figure
- **When** the DORA view is read
- **Then** each figure shows its band and the project's mapping text, and the not-measured figure renders as not measured rather than zero
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_reports_api.py::TestDora::test_figure_carries_band_and_mapping_and_not_measured_is_not_zero
- **Verified:** yes (2026-10-12)
- **Caller:** frontend/src/pages/Reports.tsx

### AC2: Different mappings are not placed on one scale

- **Given** two projects whose reports use different DORA mappings
- **When** their DORA figures are read together
- **Then** they are not placed on one comparative scale unless each figure still shows its own mapping
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_reports_api.py::TestDora::test_different_mappings_are_not_on_one_scale
- **Verified:** yes (2026-10-12)
- **Caller:** frontend/src/pages/Reports.tsx

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-12 | sdlc-studio | Created via `new` (deterministic) |
