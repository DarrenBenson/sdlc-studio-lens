# US-01M4FVNZ: Store criterion verdicts, evidence tables and retro links

> **Status:** Review
> **Delivers:** CR-01M46B00
> **Created:** 2026-10-09
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/services/parser.py, backend/src/sdlc_lens/services/documents.py, backend/src/sdlc_lens/db/models/document.py, backend/tests/test_evidence.py
> **Epic:** EP-01M4FVGC
> **Points:** 5
> **Depends on:** US-01M4FVPM

## User Story

**As a** maintainer
**I want** Store criterion verdicts, evidence tables and retro links
**So that** CR-01M46B00 is delivered by work that can be planned and checked

## Acceptance Criteria

### AC1: Each criterion keeps its Verified state and date

- **Given** a story with one criterion verified yes on a date and another verified no
- **When** the project syncs
- **Then** both states are stored, and the dated one keeps its date
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_evidence.py::test_story_criteria_and_tables_and_retro_links
- **Verified:** yes (2026-10-09)
- **Caller:** sync_project

### AC2: Verdict, decision, velocity and deploy-log tables become rows

- **Given** those four markdown tables, and a SUPERSEDED line naming one unit
- **When** the tables are parsed
- **Then** each becomes rows, and the named unit's row is retired
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_evidence.py::test_decisions_velocity_and_deploy_log_parse tests/test_evidence.py::test_story_criteria_and_tables_and_retro_links
- **Verified:** yes (2026-10-09)
- **Caller:** sync_project

### AC3: A retro links to its run, its report and its batch

- **Given** a retro naming a run and a batch, and a report stored for that run
- **When** the project syncs
- **Then** the retro links to the run, the report and each batch unit
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_evidence.py::test_story_criteria_and_tables_and_retro_links
- **Verified:** yes (2026-10-09)
- **Caller:** sync_project

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-09 | sdlc-studio | Created via `new` (deterministic) |
