# US-01M59K7A: Print the report and portfolio to A4 and export their tables as CSV

> **Status:** Review
> **Delivers:** CR-01M46B36
> **Created:** 2026-10-19
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** frontend/src/print.css, frontend/src/lib/csv.ts, frontend/src/pages/Reports.tsx, frontend/src/pages/Dashboard.tsx, frontend/src/pages/Reports.test.tsx, frontend/src/main.tsx
> **Epic:** EP-01M59KQ4
> **Depends on:** US-01M59KZE
> **Priority:** Medium
> **Points:** 5

## User Story

**As a** maintainer
**I want** Print the report and portfolio to A4 and export their tables as CSV
**So that** CR-01M46B36 is delivered by work that can be planned and checked

## Acceptance Criteria

### AC1: Print is A4 and CSV matches the figures on the page

- **Given** the print stylesheet and the cost, DORA and quality figures shown on the page
- **When** the stylesheet is read and the CSV is built from those figures
- **Then** the page size is A4, tables are not clipped, and the CSV contains the same figures
- **Verify:** shell cd frontend && npx vitest run src/lib/csv.test.ts
- **Verified:** yes (2026-10-19)
- **Caller:** frontend/src/pages/Reports.tsx

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-19 | sdlc-studio | Created via `new` (deterministic) |
