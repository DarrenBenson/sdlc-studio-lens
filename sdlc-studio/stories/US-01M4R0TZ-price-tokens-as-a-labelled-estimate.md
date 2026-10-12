# US-01M4R0TZ: Price tokens as a labelled estimate

> **Status:** Review
> **Delivers:** CR-01M46BFX
> **Created:** 2026-10-12
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/config.py, backend/src/sdlc_lens/services/report_view.py, backend/tests/test_reports_api.py, frontend/src/pages/Settings.tsx
> **Epic:** EP-01M4R0DC
> **Points:** 5
> **Priority:** High
> **Depends on:** US-01M4R0XW

## User Story

**As a** project manager
**I want** token spend priced from the report's snapshot when it has one, and from an admin price table otherwise
**So that** money is always a dated estimate, and a model with no price is never shown as free

## Acceptance Criteria

### AC1: A pricing snapshot on the report is the price used

- **Given** a signed report that carries a pricing snapshot, and an admin price table with different prices
- **When** money is shown for that report
- **Then** the snapshot's prices are used and the table's prices are not
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_reports_api.py::TestCost::test_money_uses_snapshot_when_present
- **Verified:** yes (2026-10-12)
- **Caller:** frontend/src/pages/Reports.tsx

### AC2: Otherwise the admin price table is used, and money is labelled an estimate

- **Given** a signed report with no pricing snapshot, and an admin price table
- **When** money is shown
- **Then** it uses the table, carries an estimate label, and shows the table's date
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_reports_api.py::TestCost::test_money_uses_price_table_and_labels_estimate
- **Verified:** yes (2026-10-12)
- **Caller:** frontend/src/pages/Settings.tsx

### AC3: A model with no price is unpriced, never zero

- **Given** a report whose token totals include a model the chosen price source does not price
- **When** money is shown
- **Then** that model is listed as unpriced and its money is not zero
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_reports_api.py::TestCost::test_unpriced_model_is_not_zero
- **Verified:** yes (2026-10-12)
- **Caller:** frontend/src/pages/Reports.tsx

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-12 | sdlc-studio | Created via `new` (deterministic) |
