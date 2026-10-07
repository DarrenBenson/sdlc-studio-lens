# US-01M4APH4: Rewrite the PRD to v2.0 with shipped and unstarted features

> **Status:** Review
> **Delivers:** CR-01M46BQ8
> **Created:** 2026-10-07
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** sdlc-studio/prd.md
> **Epic:** EP-01M4APGG
> **Points:** 5
> **Depends on:** US-01M4APFW
> **Estimated-by:** Grok 4.7; agent; v1

## User Story

**As a** project manager with no harness and no repo-write access
**I want** the PRD to describe the lens as an observability plane
**So that** later work is judged against that reader, not only against a developer on a homelab

## Acceptance Criteria

### AC1: The PRD is v2.0 and not marked Complete

- **Given** the PRD is version 1.3.0 and its status is Complete
- **When** it is rewritten
- **Then** the version line is `2.0.0` and the status line is `Draft`
- **Verify:** shell python3 -c 'import pathlib,sys; t=pathlib.Path("sdlc-studio/prd.md").read_text(); sys.exit(0 if "**Version:** 2.0.0" in t and "**Status:** Draft" in t else 1)'
- **Verified:** yes (2026-10-07)
- **Caller:** n/a

### AC2: The inventory names what shipped and what has not started

- **Given** v3 connections, incremental sync and the commit-sha poller have shipped, and the observability views have not
- **When** the feature inventory is read
- **Then** it lists stored GitHub connections, incremental sync and the commit-sha poller as shipped, and lists sprint reports, cost and estimation, DORA and flow, quality evidence, lessons and decisions, portfolio, and plain-language export each as Not Started
- **Verify:** shell python3 -c 'import pathlib,sys; t=pathlib.Path("sdlc-studio/prd.md").read_text().lower(); need=["stored github connections","incremental sync","commit-sha poller","sprint reports","cost and estimation","dora and flow","quality evidence","lessons and decisions","portfolio","plain-language export","not started"]; sys.exit(0 if all(n in t for n in need) else 1)'
- **Verified:** yes (2026-10-07)
- **Caller:** n/a

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-07 | sdlc-studio | Created via `new` (deterministic) |
