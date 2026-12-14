# Bug Registry

**Last Updated:** 2026-12-06

## Summary

| Status | Count |
| -------- | ------- |
| Open | 0 |
| In Progress | 0 |
| Fixed | 18 |
| Verified | 0 |
| Closed | 2 |
| Won't Fix | 0 |
| inbox | 0 |
| **Total** | **20** |

## By Severity

| Severity | Open | In Progress | Fixed | Closed |
| ---------- | ------ | ------------- | ------- | -------- |

## All Bugs

| ID | Title | Severity | Priority | Status | Epic | Story | Created |
|----|-------|----------|----------|--------|------|-------|---------|
| [BG-01KX8B82](BG-01KX8B82-path-traversal-in-spa-fallback-route-serves-arbitrary.md) | Path traversal in SPA fallback route serves arbitrary files | High | Medium | Fixed | -- | -- | 2026-07-11 |
| [BG-01KX8BFP](BG-01KX8BFP-sync-deletes-all-documents-when-the-source-returns.md) | Sync deletes all documents when the source returns empty (silent data loss) | High | Medium | Fixed | -- | -- | 2026-07-11 |
| [BG-01KX8BE8](BG-01KX8BE8-canonical-error-shape-not-applied-to-validation-422.md) | Canonical error shape not applied to validation (422) or unhandled (500) responses | High | Medium | Fixed | -- | -- | 2026-07-11 |
| [BG-01KX8BJY](BG-01KX8BJY-unrestricted-sdlc-path-allows-harvesting-arbitrary-md-files.md) | Unrestricted sdlc_path allows harvesting arbitrary .md files from the host | Medium | Medium | Fixed | -- | -- | 2026-07-11 |
| [BG-01KX8B04](BG-01KX8B04-failed-sync-can-leave-a-project-permanently-stuck.md) | Failed sync can leave a project permanently stuck in 'syncing' | Medium | Medium | Fixed | -- | -- | 2026-07-11 |
| [BG-01KX8BY1](BG-01KX8BY1-blocking-tarball-extraction-and-filesystem-walk-run-on.md) | Blocking tarball extraction and filesystem walk run on the event loop during sync | Medium | Medium | Fixed | -- | -- | 2026-07-11 |
| [BG-01KX95DB](BG-01KX95DB-ref-id-not-backfilled-after-migration-007-relationship.md) | ref_id not backfilled after migration 007: relationship resolution breaks for existing docs post-upgrade | High | Medium | Fixed | -- | -- | 2026-07-11 |
| [BG-01KX95WX](BG-01KX95WX-stored-xss-in-search-results-dangerouslysetinnerhtml-on-fts.md) | Stored XSS in search results: dangerouslySetInnerHTML on FTS snippet over synced document content | High | Medium | Fixed | -- | -- | 2026-07-11 |
| [BG-01KX95CR](BG-01KX95CR-documentview-breadcrumb-truncates-v3-ulid-ids-to-the.md) | DocumentView breadcrumb truncates v3 ULID ids to the bare prefix | Medium | Medium | Fixed | -- | -- | 2026-07-11 |
| [BG-01KX95AZ](BG-01KX95AZ-decrypt-token-raises-invalidtoken-on-a-wrong-rotated.md) | decrypt_token raises InvalidToken on a wrong/rotated key, 500-ing the whole project list | Medium | Medium | Fixed | -- | -- | 2026-07-11 |
| [BG-01KX95QP](BG-01KX95QP-sdlc-path-allowlist-bypassable-via-a-two-step.md) | sdlc_path allowlist bypassable via a two-step source_type update | Medium | Medium | Fixed | -- | -- | 2026-07-11 |
| [BG-01KXARHJ](BG-01KXARHJ-byte-unchanged-documents-keep-stale-doc-type-and.md) | Byte-unchanged documents keep stale doc_type and status after an upgrade (incomplete reparse) | Medium | Medium | Fixed | -- | -- | 2026-07-12 |
| [BG-01KXB3QF](BG-01KXB3QF-org-listing-failure-aborts-the-entire-repo-browse.md) | Org listing failure aborts the entire repo browse instead of degrading | Medium | Medium | Fixed | -- | -- | 2026-07-12 |
| [BG-01KXCG98](BG-01KXCG98-unreadable-local-file-is-treated-as-deleted-its.md) | Unreadable local file is treated as deleted: its document is destroyed and the sync reports success | High | Medium | Fixed | -- | -- | 2026-07-13 |
| [BG-01KXDFGD](BG-01KXDFGD-a-project-interrupted-mid-sync-is-stuck-in.md) | A project interrupted mid-sync is stuck in "syncing" for ever and can never sync again | High | Medium | Fixed | -- | -- | 2026-07-13 |
| [BG-01KXDGA1](BG-01KXDGA1-no-application-log-line-ever-reaches-stdout-every.md) | No application log line ever reaches stdout: every logger call in the app is silently discarded | High | Medium | Fixed | -- | -- | 2026-07-13 |
| [BG-01M46B27](BG-01M46B27-production-compose-file-pins-a-stale-image-tag.md) | Production compose file pins a stale image tag | Medium | Medium | Fixed | -- | -- | 2026-10-05 |
| [BG01M46XRK](BG-01M46XRK-backend-cannot-start-on-a-fresh-install-sqlalchemy.md) | Backend cannot start on a fresh install: SQLAlchemy 2.1 no longer installs greenlet | High | Medium | Fixed | -- | -- | 2026-10-05 |
| [BG-01M95CBJ](BG-01M95CBJ-ci-on-main-is-red-three-backend-files.md) | CI on main is red: three backend files fail ruff format, and the e2e job cannot install Chromium on Ubuntu 26.04 | High | Medium | Closed | -- | -- | 2026-12-06 |
| [BG-01M95C9Z](BG-01M95C9Z-the-e2e-suite-is-refused-at-setup-since.md) | The e2e suite is refused at setup since GitHub sign-in: global-setup creates the fixture project without signing in (401) | High | Medium | Closed | -- | -- | 2026-12-06 |

## Notes

- Bugs are numbered globally - BG0001, BG0002, and so on
- Severity: Critical > High > Medium > Low
- Critical bugs should be fixed within 24 hours
