# US-01M4AP49: Clear the 13 shipped bugs from the engagement floor

> **Status:** Review
> **Delivers:** CR-01M46BAX
> **Created:** 2026-10-07
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** sdlc-studio/bugs/BG-01KX8B04-failed-sync-can-leave-a-project-permanently-stuck.md, sdlc-studio/bugs/BG-01KX8B82-path-traversal-in-spa-fallback-route-serves-arbitrary.md, sdlc-studio/bugs/BG-01KX8BE8-canonical-error-shape-not-applied-to-validation-422.md, sdlc-studio/bugs/BG-01KX8BFP-sync-deletes-all-documents-when-the-source-returns.md, sdlc-studio/bugs/BG-01KX8BJY-unrestricted-sdlc-path-allows-harvesting-arbitrary-md-files.md, sdlc-studio/bugs/BG-01KX8BY1-blocking-tarball-extraction-and-filesystem-walk-run-on.md, sdlc-studio/bugs/BG-01KX95AZ-decrypt-token-raises-invalidtoken-on-a-wrong-rotated.md, sdlc-studio/bugs/BG-01KX95CR-documentview-breadcrumb-truncates-v3-ulid-ids-to-the.md, sdlc-studio/bugs/BG-01KX95DB-ref-id-not-backfilled-after-migration-007-relationship.md, sdlc-studio/bugs/BG-01KX95QP-sdlc-path-allowlist-bypassable-via-a-two-step.md, sdlc-studio/bugs/BG-01KX95WX-stored-xss-in-search-results-dangerouslysetinnerhtml-on-fts.md, sdlc-studio/bugs/BG-01KXARHJ-byte-unchanged-documents-keep-stale-doc-type-and.md, sdlc-studio/bugs/BG-01KXB3QF-org-listing-failure-aborts-the-entire-repo-browse.md, sdlc-studio/.config.yaml, sdlc-studio/decisions.md
> **Epic:** EP-01M4APDA
> **Points:** 2
> **Estimated-by:** Grok 4.7; agent; v1

## User Story

**As a** maintainer
**I want** the 13 bugs that shipped before the engagement floor existed recorded as individual waivers
**So that** the floor stays on for every bug filed after them

## Context

`engagement_floor.adopt_after` compares sequential id numbers. These 13 bugs are schema-v3 ULIDs, so a cutoff cannot grandfather them. A project-wide `rule:engagement-floor` waiver would also silence bugs filed later. The disposition is one waiver per bug. The floor looks the subject up with the dash stripped (`rule:engagement-floor:BG01KX8B04`, not `BG-01KX8B04`). Writing retroactive acceptance criteria for all 13 is out of scope.

## Acceptance Criteria

### AC1: Each of the 13 has its own waiver

- **Given** the floor reports these 13 as violations: BG-01KX8B04, BG-01KX8B82, BG-01KX8BE8, BG-01KX8BFP, BG-01KX8BJY, BG-01KX8BY1, BG-01KX95AZ, BG-01KX95CR, BG-01KX95DB, BG-01KX95QP, BG-01KX95WX, BG-01KXARHJ, BG-01KXB3QF
- **When** a waiver is recorded for each subject `rule:engagement-floor:<id>` using the floor's normalised id (the dash removed)
- **Then** `sdlc-studio/decisions.md` contains each of those 13 normalised subjects
- **Verify:** shell python3 -c 'import pathlib,re,sys; ids=["BG-01KX8B04","BG-01KX8B82","BG-01KX8BE8","BG-01KX8BFP","BG-01KX8BJY","BG-01KX8BY1","BG-01KX95AZ","BG-01KX95CR","BG-01KX95DB","BG-01KX95QP","BG-01KX95WX","BG-01KXARHJ","BG-01KXB3QF"]; p=pathlib.Path("sdlc-studio/decisions.md"); t=p.read_text().lower() if p.is_file() else ""; sys.exit(0 if all("rule:engagement-floor:"+re.sub(r"[^a-z0-9]","",i.lower()) in t for i in ids) else 1)'
- **Verified:** yes (2026-10-07)
- **Caller:** decisions.py waive

### AC2: The floor no longer reports them

- **Given** the same 13 bugs
- **When** `engagement_floor.py check` runs
- **Then** none of them has `violation` true
- **Verify:** shell python3 -c 'import json,os,pathlib,subprocess,sys; h=pathlib.Path.home(); cs=[os.environ.get("SDLC_STUDIO_SKILL") or "", str(h/".claude/skills/sdlc-studio"), str(h/".agents/skills/sdlc-studio")]; s=next((pathlib.Path(c)/"scripts"/"engagement_floor.py" for c in cs if c and (pathlib.Path(c)/"scripts"/"engagement_floor.py").is_file()), None); sys.exit(2) if s is None else None; ids={"BG-01KX8B04","BG-01KX8B82","BG-01KX8BE8","BG-01KX8BFP","BG-01KX8BJY","BG-01KX8BY1","BG-01KX95AZ","BG-01KX95CR","BG-01KX95DB","BG-01KX95QP","BG-01KX95WX","BG-01KXARHJ","BG-01KXB3QF"}; r=subprocess.run([sys.executable,str(s),"check","--format","json"],capture_output=True,text=True); d=json.loads(r.stdout or "{}"); bad=[u.get("id") for u in d.get("units") or [] if u.get("id") in ids and u.get("violation")]; sys.exit(1 if bad else 0)'
- **Verified:** yes (2026-10-07)
- **Caller:** engagement_floor.py check

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-07 | sdlc-studio | Created via `new` (deterministic) |
