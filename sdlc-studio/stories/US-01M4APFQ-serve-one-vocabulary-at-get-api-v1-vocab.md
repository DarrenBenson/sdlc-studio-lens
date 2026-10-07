# US-01M4APFQ: Serve one vocabulary at GET /api/v1/vocab and count the new terminal statuses

> **Status:** Review
> **Delivers:** CR-01M46BEX
> **Created:** 2026-10-07
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/main.py, backend/src/sdlc_lens/utils/sdlc_status.py, backend/src/sdlc_lens/utils/sdlc_ids.py, backend/src/sdlc_lens/services/stats.py, backend/tests/test_vocab_api.py
> **Epic:** EP-01M4APJP
> **Points:** 5
> **Depends on:** US-01M4APFW
> **Estimated-by:** Grok 4.7; agent; v1

## User Story

**As a** reviewer opening a skill 6.1 project
**I want** one vocabulary of statuses, types and id prefixes, served by the API
**So that** completion figures and labels are not copied from a 4.0 snapshot

## Acceptance Criteria

### AC1: GET /api/v1/vocab is the vocabulary

- **Given** the backend vocabulary is missing epic `Superseded`, the issue and charter types, and the IS, SC, RPT, HO and D prefixes
- **When** a client calls `GET /api/v1/vocab`
- **Then** the body includes those statuses, types and prefixes, and the terminal set includes epic `Superseded`, story `Won't Implement` and charter `Spent`
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest tests/test_vocab_api.py -q -k vocab_endpoint
- **Verified:** yes (2026-10-07)
- **Caller:** backend/src/sdlc_lens/main.py

### AC2: Those terminal statuses count in the completion figure

- **Given** completion today counts only a story in a terminal status
- **When** stats are computed for a project that has a story `Won't Implement`, an epic `Superseded` and a charter `Spent`
- **Then** each of those counts as done in the completion figure
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest tests/test_vocab_api.py -q -k terminal_counts_as_done
- **Verified:** yes (2026-10-07)
- **Caller:** backend/src/sdlc_lens/services/stats.py

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-07 | sdlc-studio | Created via `new` (deterministic) |
