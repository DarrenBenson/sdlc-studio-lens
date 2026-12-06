# CR-01M59T2D: Prevent or retire lesson LC-002 (criterion words outrun the fixture)

> **Status:** inbox
> **Difficulty:** low
> **Priority:** Medium
> **Type:** Improvement
> **Size:** M
> **Affects:** sdlc-studio/lessons.jsonl
> **Date:** 2026-10-19
> **Created-by:** sdlc-studio file
> **Raised-by:** sdlc-studio; agent; v1
> **Raised-in-batch:** RUN-01M586XB close, 2026-10-19T10:20:10Z

## Summary

The failure class LC-002 (criterion words outrun the fixture) recurred 2 time(s) after it was recorded in back-to-basics-review, while its rule was injected into the work. A rule that is read and repeated anyway needs the path it fails on fixed, not another reading and not one more check. This CR carries the class and its evidence, not a design.

Rule: A criterion is met only when its test fails without the behaviour on every case its words cover.

Behaviour asked of the agent: Name the plausible wrong implementation before writing the test, check the fixture can reach it, and ask what the test still passes with the change removed.

Hits:

- RUN-01M4R0H1 (retro:RETRO0011)
- RUN-01M586XB (retro:RETRO0012)

## Impact

Every lane and review the class reaches: each repeat of LC-002 has cost a review round, 2 so far.

## Acceptance Criteria

- [ ] The code path each recorded hit names (its finding is under Hits above) is fixed, so the failure LC-002 describes cannot recur there: RUN-01M4R0H1 (retro:RETRO0011); RUN-01M586XB (retro:RETRO0012).
- [ ] Any check this CR proposes names the lane, refusal, baseline or pin it retires, and ships only in exchange for it; a check that retires nothing is not added.
- [ ] Once the path is fixed and this CR closes Complete, LC-002 reads `graduated` in sdlc-studio/lessons.jsonl; a class that no longer describes a live failure is Rejected here instead, and the close then retires it until it recurs.

## Revision History

| Date | Author | Change |
| --- | --- | --- |
| 2026-10-19 | sdlc-studio | Raised |
