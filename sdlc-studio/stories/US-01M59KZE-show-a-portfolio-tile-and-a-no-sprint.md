# US-01M59KZE: Show a portfolio tile and a no-sprint-records tile

> **Status:** Review
> **Delivers:** CR-01M46BC2
> **Created:** 2026-10-19
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** frontend/src/pages/Dashboard.tsx, frontend/src/pages/Dashboard.test.tsx, frontend/test/pages/Dashboard.test.tsx, frontend/src/api/client.ts
> **Epic:** EP-01M59KWA
> **Depends on:** US-01M59K0E
> **Priority:** Medium
> **Points:** 5

## User Story

**As a** maintainer
**I want** Show a portfolio tile and a no-sprint-records tile
**So that** CR-01M46BC2 is delivered by work that can be planned and checked

## Acceptance Criteria

### AC1: The dashboard shows both tiles

- **Given** a portfolio payload with one sprint tile and one project that has no sprint records
- **When** the dashboard is rendered
- **Then** both tiles are shown and the empty project is not an error
- **Verify:** shell cd frontend && npx vitest run src/pages/Dashboard.test.tsx
- **Verified:** yes (2026-10-19)
- **Caller:** frontend/src/pages/Dashboard.tsx

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-19 | sdlc-studio | Created via `new` (deterministic) |
