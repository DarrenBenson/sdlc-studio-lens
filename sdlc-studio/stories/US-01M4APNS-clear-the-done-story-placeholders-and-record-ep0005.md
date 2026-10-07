# US-01M4APNS: Clear the Done-story placeholders and record EP0005's resolved question

> **Status:** Review
> **Delivers:** CR-01M46BAX
> **Created:** 2026-10-07
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** sdlc-studio/stories/US0001-register-new-project.md, sdlc-studio/stories/US0002-project-list-and-management-api.md, sdlc-studio/stories/US0003-trigger-sync-and-track-status.md, sdlc-studio/stories/US0004-settings-page-project-management.md, sdlc-studio/stories/US0005-sidebar-project-navigation.md, sdlc-studio/stories/US0006-blockquote-frontmatter-parser.md, sdlc-studio/stories/US0007-filesystem-sync-service.md, sdlc-studio/stories/US0008-change-detection-and-skip-logic.md, sdlc-studio/stories/US0009-document-deletion-detection.md, sdlc-studio/stories/US0010-fts5-search-index-management.md, sdlc-studio/stories/US0011-document-type-and-id-inference.md, sdlc-studio/stories/US0012-document-list-api.md, sdlc-studio/stories/US0013-document-detail-api.md, sdlc-studio/stories/US0014-document-list-page.md, sdlc-studio/stories/US0015-document-view-page.md, sdlc-studio/stories/US0016-status-and-type-badge-components.md, sdlc-studio/stories/US0017-statistics-api-endpoints.md, sdlc-studio/stories/US0018-dashboard-page.md, sdlc-studio/stories/US0019-project-detail-statistics-page.md, sdlc-studio/stories/US0020-progress-ring-and-chart-components.md, sdlc-studio/stories/US0021-full-text-search-api.md, sdlc-studio/stories/US0022-search-results-page.md, sdlc-studio/stories/US0023-global-search-bar.md, sdlc-studio/stories/US0024-backend-dockerfile.md, sdlc-studio/stories/US0025-frontend-dockerfile.md, sdlc-studio/stories/US0026-docker-compose-orchestration.md, sdlc-studio/stories/US0027-nginx-reverse-proxy-config.md, sdlc-studio/stories/US0028-database-schema-github-source.md, sdlc-studio/stories/US0029-github-api-source-module.md, sdlc-studio/stories/US0030-sync-engine-source-dispatch.md, sdlc-studio/stories/US0031-api-schema-source-type.md, sdlc-studio/stories/US0032-frontend-source-type-ui.md, sdlc-studio/epics/EP0005-search.md
> **Epic:** EP-01M4APDA
> **Points:** 5
> **Estimated-by:** Grok 4.7; agent; v1

## User Story

**As a** maintainer
**I want** the inherited validate errors cleared
**So that** a real finding in later work is not buried under 33 errors that were already here

## Acceptance Criteria

### AC1: validate.py check reports no errors

- **Given** 32 Done stories still contain the unfilled Story Points template token, and EP0005 records its FTS5 tokeniser ruling under Open Questions with a tick and no Resolved Questions heading
- **When** those tokens are filled with the points already on the stories, and EP0005's ruling is recorded under `## Resolved Questions`
- **Then** `validate.py check` reports 0 errors
- **Verify:** shell python3 -c 'import json,os,pathlib,subprocess,sys; h=pathlib.Path.home(); cs=[os.environ.get("SDLC_STUDIO_SKILL") or "", str(h/".claude/skills/sdlc-studio"), str(h/".agents/skills/sdlc-studio")]; s=next((pathlib.Path(c)/"scripts"/"validate.py" for c in cs if c and (pathlib.Path(c)/"scripts"/"validate.py").is_file()), None); sys.exit(2) if s is None else None; r=subprocess.run([sys.executable,str(s),"check","--format","json"],capture_output=True,text=True); m=(json.loads(r.stdout or "{}")).get("summary") or {}; sys.exit(0 if int(m.get("errors") or 0)==0 else 1)'
- **Verified:** yes (2026-10-07)
- **Caller:** validate.py check

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-07 | sdlc-studio | Created via `new` (deterministic) |
