# Sprint Report: RUN-01M586XB

## Goal

A viewer signs in with GitHub and sees only repositories they can read.

**Verdict: Judged achieved** - A viewer signs in with GitHub and the reads that were reviewed are limited to repositories they can read. Portfolio and export shipped in the same batch and are outside this sentence.

> **Run:** 2026-10-18T18:57:44Z to 2026-10-19T10:20:28Z (15.4h)
> **Verified on:** 349b702a185622c113432f5ba2d7719a8e904637   **Fingerprint:** d3ee004d365ff8fe

## Estimates

How far the plan's forecast was from what the run took. Points are compared over the
delivered units; minutes over the units' own measured minutes, summed over the units that also
carry a forecast; tokens over the whole run. The run's wall-clock span stands on its own
line with no ratio. Ratio is actual over forecast.

| Measure | Forecast | Actual | Ratio | Over |
| --- | --- | --- | --- | --- |
| Points | 48 | 48 | 1.0x | 9 of 9 delivered unit(s) |
| Minutes | NOT MEASURED - the plan recorded no minute forecast for any unit | NOT MEASURED - no unit carries a measured time (an In Progress span or agent minutes) | NOT MEASURED - needs both a forecast and an actual | the whole run: forecast over 0 of 9 unit(s) planned or added and not dropped; no unit carries both a forecast and a measured time |
| Wall-clock span | not forecast | 922.7 | no ratio | the run's minutes, start to end, so waiting counts; the forecast is active work, so the two are not compared |
| Tokens | 1,200,000 | NOT MEASURED - the run carries no meter stamp and no session token baseline | NOT MEASURED - withheld - no delegated spend was supplied, so the actual is the main-thread meter alone, which cannot see a delegated agent's spend; each lane records its builder's total with `sprint lane return --tokens N` | the whole run: forecast over 9 of 9 unit(s) planned or added and not dropped; actual is the run meter, a lower bound |

Each cell names its source. A figure labelled agent minutes or agent tokens sums the agent
totals tagged to that unit; an unlabelled one is measured over the unit's own open span. The
actual on the Minutes row above sums these minutes over the units that also carry a forecast;
spans of units open at the same time overlap, so that sum can exceed the wall-clock span.

| Unit | Forecast minutes | Minutes | Forecast tokens | Tokens |
| --- | --- | --- | --- | --- |
| US01M59H3J | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59H3J --delegated-minutes M` | 200,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59H3J --delegated-minutes M` |
| US01M59HPS | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59HPS --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59HPS --delegated-minutes M` |
| US01M59HFV | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59HFV --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59HFV --delegated-minutes M` |
| US01M59HTP | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59HTP --delegated-minutes M` | 200,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59HTP --delegated-minutes M` |
| US01M59K0E | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59K0E --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59K0E --delegated-minutes M` |
| US01M59KZE | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59KZE --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59KZE --delegated-minutes M` |
| US01M59K7A | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59K7A --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59K7A --delegated-minutes M` |
| US01M59KE1 | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59KE1 --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59KE1 --delegated-minutes M` |
| US01M59K6W | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59K6W --delegated-minutes M` | 50,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M59K6W --delegated-minutes M` |

## Delivered to plan

| Measure | Units | Points |
| --- | --- | --- |
| Planned | 3 | NOT MEASURED - not in the plan snapshot: CR01M46BZJ, CR01M46BC2, CR01M46B36 |
| Delivered of the plan | 0 | 0 |
| Added mid-run and delivered | 9 of 9 added | 48 |
| Dropped | 3 | NOT MEASURED - not in the plan snapshot: CR01M46BZJ, CR01M46BC2, CR01M46B36 |
| Carried undelivered | 0 | 0 |

Points here are the sizes the plan recorded: a unit resized since keeps its planned size and
shows its current size below, and an added unit is sized when it is added. Added units are work
outside the plan and are never counted as delivering it. Points delivered at their current
size, plan and added together: 48.

| Unit | Planned points | Points | Outcome | Review rounds |
| --- | --- | --- | --- | --- |
| CR01M46BZJ | NOT MEASURED - not in the plan snapshot | NOT MEASURED - no Points on the unit | dropped - Decomposed into the stories that carry the checks | 0 |
| CR01M46BC2 | NOT MEASURED - not in the plan snapshot | NOT MEASURED - no Points on the unit | dropped - Decomposed into the stories that carry the checks | 0 |
| CR01M46B36 | NOT MEASURED - not in the plan snapshot | NOT MEASURED - no Points on the unit | dropped - Decomposed into the stories that carry the checks | 0 |
| US01M59H3J | 8 | 8 | added - no reason recorded; delivered | 1 |
| US01M59HPS | 5 | 5 | added - no reason recorded; delivered | 1 |
| US01M59HFV | 5 | 5 | added - no reason recorded; delivered | 1 |
| US01M59HTP | 8 | 8 | added - no reason recorded; delivered | 2 |
| US01M59K0E | 5 | 5 | added - no reason recorded; delivered | 1 |
| US01M59KZE | 5 | 5 | added - no reason recorded; delivered | 1 |
| US01M59K7A | 5 | 5 | added - no reason recorded; delivered | 2 |
| US01M59KE1 | 5 | 5 | added - no reason recorded; delivered | 2 |
| US01M59K6W | 2 | 2 | added - no reason recorded; delivered | 1 |

## Known issues handed over

1 open finding(s) raised in the run, 0 close gap(s), 0 carried unit(s)

| Issue | Priority | Detail |
| --- | --- | --- |
| CR-01M59T2D | Medium | Prevent or retire lesson LC-002 (criterion words outrun the fixture) - not-stop-ship, ruled by independent review |

## Sign-off

| Signed by | Date | Fingerprint signed |
| --- | --- | --- |
| Darren Benson | 2026-10-21T07:19:48Z | d3ee004d365ff8fe |

Signing records the principal, the date and this report's fingerprint against RUN-01M586XB.

## Appendix

### Tokens by model

NOT MEASURED - the run carries no meter stamp and no session token baseline (consulted sdlc-studio/.local/run-state.json)

Delegated: NOT MEASURED - no delegated agent supplied a total, which is not the same fact as no work having been delegated.

### DORA

| Key | This run | Mapping | Elite band | Derived from |
| --- | --- | --- | --- | --- |
| Deployment frequency | 4 | a push to main IS the deployment in this trunk-based repository: there is no separate deploy step, and CI on that commit is what decides whether the change stood up; with no forge run data a deployment is counted as a commit on main inside the run window | on demand | git history - 4 commit(s) on main inside the run window |
| Lead time for changes | 0h 50m | the span from the run's first commit on main to its last - per-commit lead time is not derived, because the work is committed locally and pushed in batches | under a day | git history - first to last of 4 commit(s) |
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
| LC-002 | criterion words outrun the fixture | graduating (CR01M59T2D) | 1 | 2 |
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
