# US-01M4APFD: Add a project-manager persona and rewrite the developer persona

> **Status:** Review
> **Delivers:** CR-01M46BQ8
> **Created:** 2026-10-07
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** sdlc-studio/personas.md, sdlc-studio/personas/seats/elena-foss.md
> **Epic:** EP-01M4APGG
> **Points:** 3
> **Depends on:** US-01M4APFW
> **Estimated-by:** Grok 4.7; agent; v1

## User Story

**As a** project manager with no harness and no repo-write access
**I want** a persona that states those constraints, and the developer persona rewritten on the same model
**So that** stories for this product are designed for that reader

## Acceptance Criteria

### AC1: Personas validate with no layout warning

- **Given** `validate.py personas` warns that `personas.md` is a legacy flat file
- **When** the developer persona and a new project-manager persona live in the persona registry
- **Then** `validate.py personas` reports no errors and no warnings
- **Verify:** shell python3 -c 'import json,os,pathlib,subprocess,sys; h=pathlib.Path.home(); cs=[os.environ.get("SDLC_STUDIO_SKILL") or "", str(h/".claude/skills/sdlc-studio"), str(h/".agents/skills/sdlc-studio")]; s=next((pathlib.Path(c)/"scripts"/"validate.py" for c in cs if c and (pathlib.Path(c)/"scripts"/"validate.py").is_file()), None); sys.exit(2) if s is None else None; r=subprocess.run([sys.executable,str(s),"personas","--format","json"],capture_output=True,text=True); m=(json.loads(r.stdout or "{}")).get("summary") or {}; sys.exit(0 if r.returncode==0 and int(m.get("errors") or 0)==0 and int(m.get("warnings") or 0)==0 else 1)'
- **Verified:** yes (2026-10-07)
- **Caller:** validate.py personas

### AC2: The project-manager persona states the constraint

- **Given** the new persona is the primary design target and the developer remains secondary
- **When** the persona text is read
- **Then** it states no harness and no repo-write access, and the product seat no longer says the single user is a developer on a homelab
- **Verify:** shell python3 -c 'import pathlib,sys; root=pathlib.Path("sdlc-studio/personas"); blob="\n".join(p.read_text() for p in root.rglob("*.md")); seat=pathlib.Path("sdlc-studio/personas/seats/elena-foss.md").read_text(); sys.exit(0 if "no harness" in blob and "repo-write" in blob and "the single user of this dashboard" not in seat else 1)'
- **Verified:** yes (2026-10-07)
- **Caller:** n/a

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-07 | sdlc-studio | Created via `new` (deterministic) |
