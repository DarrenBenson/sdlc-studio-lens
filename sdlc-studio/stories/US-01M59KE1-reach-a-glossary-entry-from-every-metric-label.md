# US-01M59KE1: Reach a glossary entry from every metric label

> **Status:** Review
> **Delivers:** CR-01M46B36
> **Created:** 2026-10-19
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** frontend/src/lib/glossary.ts, frontend/src/components/MetricLabel.tsx, frontend/src/pages/Reports.tsx, frontend/src/pages/Reports.test.tsx
> **Epic:** EP-01M59KQ4
> **Priority:** Medium
> **Points:** 5

## User Story

**As a** maintainer
**I want** Reach a glossary entry from every metric label
**So that** CR-01M46B36 is delivered by work that can be planned and checked

## Acceptance Criteria

### AC1: Each metric label on cost, DORA and quality reaches its glossary entry

- **Given** a report page with cost, DORA and quality figures
- **When** a reader opens a metric label
- **Then** the plain-language glossary entry for that label is shown
- **Verify:** shell cd frontend && npx vitest run src/pages/Reports.test.tsx -t glossary
- **Verified:** yes (2026-10-19)
- **Caller:** frontend/src/pages/Reports.tsx

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-19 | sdlc-studio | Created via `new` (deterministic) |
