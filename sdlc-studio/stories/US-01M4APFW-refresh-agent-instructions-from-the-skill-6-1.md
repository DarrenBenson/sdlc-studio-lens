# US-01M4APFW: Refresh agent instructions from the skill 6.1 template

> **Status:** Review
> **Delivers:** CR-01M46BAX
> **Created:** 2026-10-07
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Affects:** AGENTS.md, CLAUDE.md
> **Epic:** EP-01M4APDA
> **Points:** 2
> **Estimated-by:** Grok 4.7; agent; v1

## User Story

**As a** maintainer
**I want** agent instructions taken from the skill 6.1 template
**So that** an agent on any tool is told where the skill is, and that review is independent of the author

## Acceptance Criteria

### AC1: Instructions validate clean

- **Given** `validate.py instructions` currently reports three warnings (no independent-review rule, a tool-specific skill path, and an undefined `<skill>` placeholder)
- **When** AGENTS.md is refreshed from `templates/agent-instructions.md`, keeping this project's own sections
- **Then** `validate.py instructions` reports no errors and no warnings
- **Verify:** shell python3 -c 'import json,os,pathlib,subprocess,sys; h=pathlib.Path.home(); cs=[os.environ.get("SDLC_STUDIO_SKILL") or "", str(h/".claude/skills/sdlc-studio"), str(h/".agents/skills/sdlc-studio")]; s=next((pathlib.Path(c)/"scripts"/"validate.py" for c in cs if c and (pathlib.Path(c)/"scripts"/"validate.py").is_file()), None); sys.exit(2) if s is None else None; r=subprocess.run([sys.executable,str(s),"instructions","--format","json"],capture_output=True,text=True); m=(json.loads(r.stdout or "{}")).get("summary") or {}; sys.exit(0 if r.returncode==0 and int(m.get("errors") or 0)==0 and int(m.get("warnings") or 0)==0 else 1)'
- **Verified:** yes (2026-10-07)
- **Caller:** validate.py instructions

### AC2: CLAUDE.md still points at AGENTS.md

- **Given** CLAUDE.md is the Claude Code entry point
- **When** the instructions are refreshed
- **Then** CLAUDE.md still imports AGENTS.md
- **Verify:** grep "@AGENTS.md" CLAUDE.md
- **Verified:** yes (2026-10-07)
- **Caller:** n/a

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-07 | sdlc-studio | Created via `new` (deterministic) |
