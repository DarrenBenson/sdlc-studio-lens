# US-01M4APC2: Store the 6.1 header fields, show them, and bump the parser epoch

> **Status:** Review
> **Delivers:** CR-01M46BEX
> **Created:** 2026-10-07
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/services/parser.py, backend/src/sdlc_lens/db/models/document.py, frontend/src/pages/DocumentView.tsx, backend/tests/test_61_headers.py, frontend/src/pages/DocumentView.test.tsx
> **Epic:** EP-01M4APJP
> **Points:** 5
> **Depends on:** US-01M4APFW, US-01M4AP74
> **Estimated-by:** Grok 4.7; agent; v1

## User Story

**As a** reviewer reading a document
**I want** `Size`, `Affects`, `Estimated-by` and `Delivered-by` stored and shown
**So that** a project synced before this change picks the fields up on its next sync

## Acceptance Criteria

### AC1: The four headers are stored and the parser epoch is bumped

- **Given** `PARSER_EPOCH` is 1 and those headers are not columns
- **When** a document carrying them is parsed, and a row still on the previous epoch is synced again
- **Then** the four values are stored on the document and the re-sync re-parses the old row
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest tests/test_61_headers.py -q
- **Verified:** yes (2026-10-07)
- **Caller:** backend/src/sdlc_lens/services/sync_engine.py

### AC2: The document view shows the four fields

- **Given** a document with those four headers stored
- **When** the document view renders
- **Then** each field is shown by name
- **Verify:** shell cd frontend && npx vitest run src/pages/DocumentView.test.tsx -t "6.1 header fields"
- **Verified:** yes (2026-10-07)
- **Caller:** frontend/src/pages/DocumentView.tsx

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-07 | sdlc-studio | Created via `new` (deterministic) |
