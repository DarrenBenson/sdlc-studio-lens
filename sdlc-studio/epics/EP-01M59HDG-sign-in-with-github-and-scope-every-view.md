# EP-01M59HDG: Sign in with GitHub and scope every view

> **Status:** Draft
> **Derived Point Total:** 26
> **Parent:** CR-01M46BZJ
> **Created:** 2026-10-19
> **Created-by:** sdlc-studio new
> **Raised-by:** sdlc-studio; agent; v1
> **Size:** XL

## Summary

Decomposed from CR-01M46BZJ. Delivers the work CR-01M46BZJ requested.

## Story Breakdown

- [ ] [US-01M59HPS: Refuse an API call that has no session](../stories/US-01M59HPS-refuse-an-api-call-that-has-no-session.md)
- [ ] [US-01M59HTP: Hide a project the signed-in viewer cannot read](../stories/US-01M59HTP-hide-a-project-the-signed-in-viewer-cannot.md)
- [ ] [US-01M59HFV: Refuse a mutation from a non-admin and never return a token](../stories/US-01M59HFV-refuse-a-mutation-from-a-non-admin-and.md)
- [ ] [US-01M59H3J: Sync through a GitHub App installation and keep a legacy PAT working](../stories/US-01M59H3J-sync-through-a-github-app-installation-and-keep.md)

## Acceptance Criteria (Epic Level)

- [ ] An unauthenticated request to any API route other than health and login is refused
- [ ] A signed-in viewer without read access to a project's repo cannot see it in lists, search results, stats or by direct URL, each shown by a test against a mocked GitHub
- [ ] Every mutating route refuses a non-admin, and no response ever carries a token
- [ ] A project synced through the app installation needs no stored PAT; a legacy PAT project still syncs until re-linked

> Carried from the request. Author each story's own ACs against its
> slice while grooming - these are the epic's completion bar, not any
> single story's.

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-19 | sdlc-studio | Created via `new` (deterministic) |
