# US-01M4APDJ: Take badge, list, detail and tree vocabulary from GET /api/v1/vocab

> **Status:** Review
> **Delivers:** CR-01M46BEX
> **Created:** 2026-10-07
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** frontend/src/components/StatusBadge.tsx, frontend/src/pages/DocumentList.tsx, frontend/src/pages/ProjectDetail.tsx, frontend/src/lib/buildTree.ts, frontend/src/api/client.ts, frontend/src/components/StatusBadge.test.tsx
> **Epic:** EP-01M4APJP
> **Points:** 5
> **Depends on:** US-01M4APFW, US-01M4APFQ
> **Estimated-by:** Grok 4.7; agent; v1

## User Story

**As a** reviewer
**I want** the badge, the document list, the project detail chart and the tree to take their vocabulary from `GET /api/v1/vocab`
**So that** a status the backend knows cannot be missing a colour or a label

## Acceptance Criteria

### AC1: The four hardcoded copies are gone

- **Given** `STATUS_CLASSES`, `TYPE_OPTIONS`, `STATUS_OPTIONS`, `STATUS_ORDER` and `ID_PREFIXES` are local copies of the vocabulary
- **When** those screens render
- **Then** those constants are gone and `frontend/src/api/client.ts` requests `/vocab`
- **Verify:** shell python3 -c 'import pathlib,sys; checks=[("frontend/src/components/StatusBadge.tsx","STATUS_CLASSES"),("frontend/src/pages/DocumentList.tsx","TYPE_OPTIONS"),("frontend/src/pages/DocumentList.tsx","STATUS_OPTIONS"),("frontend/src/pages/ProjectDetail.tsx","STATUS_ORDER"),("frontend/src/lib/buildTree.ts","ID_PREFIXES")]; bad=[f+":"+n for f,n in checks if n in pathlib.Path(f).read_text()]; client=pathlib.Path("frontend/src/api/client.ts").read_text(); sys.exit(0 if not bad and "/vocab" in client else 1)'
- **Verified:** yes (2026-10-07)
- **Caller:** frontend/src/api/client.ts

### AC2: Every vocabulary status has a badge colour

- **Given** the badge colours come from the vocabulary response
- **When** the badge is rendered for a status the vocabulary contains
- **Then** a test fails if any such status has no colour
- **Verify:** shell cd frontend && npx vitest run src/components/StatusBadge.test.tsx -t "every vocabulary status has a badge colour"
- **Verified:** yes (2026-10-07)
- **Caller:** frontend/src/components/StatusBadge.tsx

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-07 | sdlc-studio | Created via `new` (deterministic) |
