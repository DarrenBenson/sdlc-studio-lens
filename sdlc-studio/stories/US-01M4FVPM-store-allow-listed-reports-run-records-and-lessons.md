# US-01M4FVPM: Store allow-listed reports, run records and lessons on every sync path

> **Status:** Review
> **Delivers:** CR-01M46BKF
> **Created:** 2026-10-09
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** backend/src/sdlc_lens/services/sync_engine.py, backend/src/sdlc_lens/services/github_source.py, backend/src/sdlc_lens/db/models/__init__.py, backend/tests/test_ingest.py
> **Epic:** EP-01M4FV1A
> **Points:** 8

## User Story

**As a** maintainer
**I want** Store allow-listed reports, run records and lessons on every sync path
**So that** CR-01M46BKF is delivered by work that can be planned and checked

## Acceptance Criteria

### AC1: Reports, run records and lessons are stored on every sync path

- **Given** a fixture project with a report JSON, a run record and lessons.jsonl
- **When** the local walk, the tarball extract and an incremental Trees sync run
- **Then** each file is stored as a record of the matching kind
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_ingest.py::test_local_sync_stores_reports_runs_and_lessons tests/test_ingest.py::test_tarball_bytes_store_the_same_records tests/test_ingest.py::test_incremental_tree_stores_a_record
- **Verified:** yes (2026-10-09)
- **Caller:** sync_project

### AC2: Dot-directories, symlinks and other JSON are not admitted

- **Given** a `.local` file, a symlink and a JSON file outside the allow-list
- **When** the local sync runs
- **Then** none of them is stored
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_ingest.py::TestClassify::test_dot_dir_symlink_shape_and_other_json_are_not_admitted tests/test_ingest.py::test_local_sync_stores_reports_runs_and_lessons
- **Verified:** yes (2026-10-09)
- **Caller:** sync_project

### AC3: A record over its cap is named and not parsed

- **Given** a report larger than the one-mebibyte cap
- **When** the project syncs
- **Then** the record is stored as capped, with no parsed child, and the path is on sync notices
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_ingest.py::test_over_cap_is_named_and_not_parsed
- **Verified:** yes (2026-10-09)
- **Caller:** sync_project

### AC4: Adding records does not delete markdown documents

- **Given** a project that already holds a markdown document
- **When** a report record appears on the next sync
- **Then** the document is still there and nothing was deleted
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_ingest.py::test_records_do_not_delete_markdown
- **Verified:** yes (2026-10-09)
- **Caller:** sync_project

### AC5: A stale record epoch re-parses stored bytes

- **Given** a stored report whose parser epoch is behind
- **When** the next sync has no new bytes for that path
- **Then** the child row is rebuilt from the stored text
- **Verify:** shell cd backend && PYTHONPATH=src .venv/bin/python -m pytest -q tests/test_ingest.py::test_stale_epoch_reparses_without_new_bytes
- **Verified:** yes (2026-10-09)
- **Caller:** sync_project

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-09 | sdlc-studio | Created via `new` (deterministic) |
