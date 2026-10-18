# Sprint Report: RUN-01M4R0H1

## Goal

Maya can read a sprint's cost, flow, quality and what was learned.

**Verdict: Judged achieved** - Maya can read cost, flow, quality and lessons from the signed report.

> **Run:** 2026-10-12T12:20:23Z to 2026-10-12T14:35:33Z (2.3h)
> **Verified on:** cc7265e29418dd6a9b7911c6640bd12ef3526e82   **Fingerprint:** b9db9e4a115440a1

## Estimates

How far the plan's forecast was from what the run took. Points are compared over the
delivered units; minutes over the units' own measured minutes, summed over the units that also
carry a forecast; tokens over the whole run. The run's wall-clock span stands on its own
line with no ratio. Ratio is actual over forecast.

| Measure | Forecast | Actual | Ratio | Over |
| --- | --- | --- | --- | --- |
| Points | 32 | 32 | 1.0x | 6 of 6 delivered unit(s) |
| Minutes | NOT MEASURED - the plan recorded no minute forecast for any unit | NOT MEASURED - no unit carries both a forecast and a measured time | NOT MEASURED - needs both a forecast and an actual | the whole run: forecast over 0 of 6 unit(s) planned or added and not dropped; no unit carries both a forecast and a measured time |
| Wall-clock span | not forecast | 135.2 | no ratio | the run's minutes, start to end, so waiting counts; the forecast is active work, so the two are not compared |
| Tokens | 800,000 | NOT MEASURED - the run carries no meter stamp and no session token baseline | NOT MEASURED - withheld - no delegated spend was supplied, so the actual is the main-thread meter alone, which cannot see a delegated agent's spend; each lane records its builder's total with `sprint lane return --tokens N` | the whole run: forecast over 6 of 6 unit(s) planned or added and not dropped; actual is the run meter, a lower bound |

Each cell names its source. A figure labelled agent minutes or agent tokens sums the agent
totals tagged to that unit; an unlabelled one is measured over the unit's own open span. The
actual on the Minutes row above sums these minutes over the units that also carry a forecast;
spans of units open at the same time overlap, so that sum can exceed the wall-clock span.

| Unit | Forecast minutes | Minutes | Forecast tokens | Tokens |
| --- | --- | --- | --- | --- |
| BG01M46XRK | NOT MEASURED - not in the plan | 9.0 | 25,000 | NOT MEASURED - not recorded on its In Progress span |
| US01M4R0XW | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4R0XW --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4R0XW --delegated-minutes M` |
| US01M4R0TZ | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4R0TZ --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4R0TZ --delegated-minutes M` |
| US01M4R0HM | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4R0HM --delegated-minutes M` | 200,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4R0HM --delegated-minutes M` |
| US01M4R0JW | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4R0JW --delegated-minutes M` | 200,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4R0JW --delegated-minutes M` |
| US01M4R0Z3 | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4R0Z3 --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4R0Z3 --delegated-minutes M` |

## Delivered to plan

| Measure | Units | Points |
| --- | --- | --- |
| Planned | 6 | 32 |
| Delivered of the plan | 6 | 32 |
| Added mid-run and delivered | 0 of 0 added | 0 |
| Dropped | 0 | 0 |
| Carried undelivered | 0 | 0 |

Points here are the sizes the plan recorded: a unit resized since keeps its planned size and
shows its current size below, and an added unit is sized when it is added. Added units are work
outside the plan and are never counted as delivering it. Points delivered at their current
size, plan and added together: 32.

| Unit | Planned points | Points | Outcome | Review rounds |
| --- | --- | --- | --- | --- |
| BG01M46XRK | 1 | 1 | delivered | 1 |
| US01M4R0XW | 5 | 5 | delivered | 2 |
| US01M4R0TZ | 5 | 5 | delivered | 2 |
| US01M4R0HM | 8 | 8 | delivered | 2 |
| US01M4R0JW | 8 | 8 | delivered | 2 |
| US01M4R0Z3 | 5 | 5 | delivered | 1 |

## Known issues handed over

0 open finding(s) raised in the run, 1 close gap(s), 0 carried unit(s)

| Issue | Priority | Detail |
| --- | --- | --- |
| checklist | close gap | tick-verification: Ticked criteria the tree supports - 1 ticked criterion/criteria unsupported |

## Sign-off

| Signed by | Date | Fingerprint signed |
| --- | --- | --- |
| Darren Benson | 2026-10-18T18:34:18Z | b9db9e4a115440a1 |

Signing records the principal, the date and this report's fingerprint against RUN-01M4R0H1.

## Appendix

### Tokens by model

NOT MEASURED - the run carries no meter stamp and no session token baseline (consulted sdlc-studio/.local/run-state.json)

Delegated: NOT MEASURED - no delegated agent supplied a total, which is not the same fact as no work having been delegated.

### DORA

| Key | This run | Mapping | Elite band | Derived from |
| --- | --- | --- | --- | --- |
| Deployment frequency | 2 | a push to main IS the deployment in this trunk-based repository: there is no separate deploy step, and CI on that commit is what decides whether the change stood up; with no forge run data a deployment is counted as a commit on main inside the run window | on demand | git history - 2 commit(s) on main inside the run window |
| Lead time for changes | 0h 6m | the span from the run's first commit on main to its last - per-commit lead time is not derived, because the work is committed locally and pushed in batches | under a day | git history - first to last of 2 commit(s) |
| Change failure rate | NOT MEASURED - no forge run data | a push to main IS the deployment in this trunk-based repository: there is no separate deploy step, and CI on that commit is what decides whether the change stood up; the rate is the share of push-triggered CI runs on main that concluded failure or timed out - a cancelled or skipped run is not a failed deployment | 0-15% | no push-triggered CI run is readable for this run window |
| Time to restore | NOT MEASURED - no forge run data | per red streak on main, in creation order, the span from its first failure's conclusion to the conclusion of the first push-triggered run created after it that concluded success, floored at zero; the median over the window's restored streaks, or not restored while the window's last streak is still red | under an hour | no push-triggered CI run is readable for this run window |

### Calibration

| Rate | Value | Source |
| --- | --- | --- |
| Tokens per point | 25,000 | seed |
| Minutes per point | NOT MEASURED - the plan snapshot records no rate | not measured |

### Rulings

Persona seats ruled 0 time(s), 0 of them by citing a
precedent; the operator ruled 0 time(s).

### Waivers in force

no gate stood down for this seal - the log was read and carries no accepted waiver dated inside this report's window

### Lessons

8 lesson class(es) in force at this close.

| Lesson | Class | State | Hits this run | Hits in total |
| --- | --- | --- | --- | --- |
| LC-001 | mutant never applied | active | 0 | 0 |
| LC-002 | criterion words outrun the fixture | active | 1 | 1 |
| LC-003 | mechanism reaches no caller | graduating (CR01M4G3V7) | 0 | 2 |
| LC-004 | premise not executed | active | 0 | 0 |
| LC-005 | repair breaks its neighbour | active | 0 | 0 |
| LC-006 | absence read as an answer | active | 0 | 0 |
| LC-007 | shared machine resources exhausted | active | 0 | 0 |
| LC-008 | constraint added without retirement | active | 0 | 0 |

### Not measured

Close checklist rows this run gave nothing to measure. Nothing is known to be wrong, so none is
a known issue; nothing is known to be right, so none reads as done.

| Row | State | Why |
| --- | --- | --- |
| cost: Cost, velocity and estimate accuracy | not measured | no per-unit telemetry, no measured run total and no supplied sprint total, so what this sprint cost is not attributable - which is not zero |
