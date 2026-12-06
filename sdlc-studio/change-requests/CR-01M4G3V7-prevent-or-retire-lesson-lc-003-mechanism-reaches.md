# CR-01M4G3V7: Prevent or retire lesson LC-003 (mechanism reaches no caller)

> **Status:** inbox
> **Difficulty:** low
> **Priority:** Medium
> **Type:** Improvement
> **Size:** M
> **Affects:** sdlc-studio/lessons.jsonl
> **Date:** 2026-10-09
> **Created-by:** sdlc-studio file
> **Raised-by:** sdlc-studio; agent; v1
> **Raised-in-batch:** RUN-01M4FSND close, 2026-10-09T10:31:24Z

## Summary

The failure class LC-003 (mechanism reaches no caller) recurred 2 time(s) after it was recorded in back-to-basics-review, while its rule was injected into the work. A rule that is read and repeated anyway needs the path it fails on fixed, not another reading and not one more check. This CR carries the class and its evidence, not a design.

Rule: A mechanism is not delivered until the command people actually run calls it.

Behaviour asked of the agent: Exercise every claim through the shipped CLI entry point in a throwaway fixture, and pin the reader of a derivation, not only the function that derives it.

Hits:

- RUN-01M4B28Q on BG0961 (retro:RETRO0009)
- RUN-01M4FSND (retro:RETRO-0010)

## Impact

Every lane and review the class reaches: each repeat of LC-003 has cost a review round, 2 so far.

## Acceptance Criteria

- [ ] The code path each recorded hit names (its finding is under Hits above) is fixed, so the failure LC-003 describes cannot recur there: RUN-01M4B28Q on BG0961; RUN-01M4FSND (retro:RETRO-0010).
- [ ] Any check this CR proposes names the lane, refusal, baseline or pin it retires, and ships only in exchange for it; a check that retires nothing is not added.
- [ ] Once the path is fixed and this CR closes Complete, LC-003 reads `graduated` in sdlc-studio/lessons.jsonl; a class that no longer describes a live failure is Rejected here instead, and the close then retires it until it recurs.

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-09 | sdlc-studio | Raised |
