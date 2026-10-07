# EP-01M4APDA: Re-baseline the lens workspace on skill 6.1

> **Status:** Draft
> **Derived Point Total:** 9
> **Parent:** CR-01M46BAX
> **Created:** 2026-10-07
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Size:** L

## Summary

Decomposed from CR-01M46BAX. Delivers the work CR-01M46BAX requested.

## Story Breakdown

- [ ] [US-01M4APFW: Refresh agent instructions from the skill 6.1 template](../stories/US-01M4APFW-refresh-agent-instructions-from-the-skill-6-1.md)
- [ ] [US-01M4APNS: Clear the Done-story placeholders and record EP0005's resolved question](../stories/US-01M4APNS-clear-the-done-story-placeholders-and-record-ep0005.md)
- [ ] [US-01M4AP49: Clear the 13 shipped bugs from the engagement floor](../stories/US-01M4AP49-clear-the-13-shipped-bugs-from-the-engagement.md)

## Acceptance Criteria (Epic Level)

- [ ] AGENTS.md is refreshed from the 6.1 `templates/agent-instructions.md`, keeping the project sections, and `validate.py instructions` reports no finding
- [ ] The 32 Done stories whose Story Points field is still the unfilled TBD template token and EP0005's unanswered Open Question are resolved or recorded as baselined debt, and `validate.py check` reports 0 errors
- [ ] The 13 shipped v3 bugs the engagement-floor lane would fail are either planned retroactively or covered by a recorded waiver (`decisions.py waive`)
- [ ] `reconcile.py detect` reports 0 drift and `sdlc-studio/.version` records skill 6.1.0

> Carried from the request. Author each story's own ACs against its
> slice while grooming - these are the epic's completion bar, not any
> single story's.

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-07 | sdlc-studio | Created via `new` (deterministic) |
