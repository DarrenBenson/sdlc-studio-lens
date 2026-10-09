# Sprint Report: RUN-01M4FSND

## Goal

Maya can open a project and read its last signed sprint report.

**Verdict: Judged achieved** - Maya can open a project and read the latest signed report, with earlier reports kept as history.

> **Run:** 2026-10-09T07:39:15Z to 2026-10-09T10:31:38Z (2.9h)
> **Verified on:** 2587464c39bc135440ef378ea0868b4976f96ade   **Fingerprint:** 6bd890d9f6633ca1

## Estimates

How far the plan's forecast was from what the run took. Points are compared over the
delivered units; minutes over the units' own measured minutes, summed over the units that also
carry a forecast; tokens over the whole run. The run's wall-clock span stands on its own
line with no ratio. Ratio is actual over forecast.

| Measure | Forecast | Actual | Ratio | Over |
| --- | --- | --- | --- | --- |
| Points | 21 | 21 | 1.0x | 3 of 3 delivered unit(s) |
| Minutes | NOT MEASURED - the plan recorded no minute forecast for any unit | NOT MEASURED - no unit carries a measured time (an In Progress span or agent minutes) | NOT MEASURED - needs both a forecast and an actual | the whole run: forecast over 0 of 3 unit(s) planned or added and not dropped; no unit carries both a forecast and a measured time |
| Wall-clock span | not forecast | 172.4 | no ratio | the run's minutes, start to end, so waiting counts; the forecast is active work, so the two are not compared |
| Tokens | 525,000 | NOT MEASURED - the run carries no meter stamp and no session token baseline | NOT MEASURED - withheld - no delegated spend was supplied, so the actual is the main-thread meter alone, which cannot see a delegated agent's spend; each lane records its builder's total with `sprint lane return --tokens N` | the whole run: forecast over 3 of 3 unit(s) planned or added and not dropped; actual is the run meter, a lower bound |

Each cell names its source. A figure labelled agent minutes or agent tokens sums the agent
totals tagged to that unit; an unlabelled one is measured over the unit's own open span. The
actual on the Minutes row above sums these minutes over the units that also carry a forecast;
spans of units open at the same time overlap, so that sum can exceed the wall-clock span.

| Unit | Forecast minutes | Minutes | Forecast tokens | Tokens |
| --- | --- | --- | --- | --- |
| US01M4FVPM | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4FVPM --delegated-minutes M` | 200,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4FVPM --delegated-minutes M` |
| US01M4FVNZ | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4FVNZ --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4FVNZ --delegated-minutes M` |
| US01M4FVSQ | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4FVSQ --delegated-minutes M` | 200,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4FVSQ --delegated-minutes M` |

## Delivered to plan

| Measure | Units | Points |
| --- | --- | --- |
| Planned | 3 | NOT MEASURED - not in the plan snapshot: CR01M46BKF, CR01M46B00, CR01M46B9P |
| Delivered of the plan | 0 | 0 |
| Added mid-run and delivered | 3 of 3 added | 21 |
| Dropped | 3 | NOT MEASURED - not in the plan snapshot: CR01M46BKF, CR01M46B00, CR01M46B9P |
| Carried undelivered | 0 | 0 |

Points here are the sizes the plan recorded: a unit resized since keeps its planned size and
shows its current size below, and an added unit is sized when it is added. Added units are work
outside the plan and are never counted as delivering it. Points delivered at their current
size, plan and added together: 21.

| Unit | Planned points | Points | Outcome | Review rounds |
| --- | --- | --- | --- | --- |
| CR01M46BKF | NOT MEASURED - not in the plan snapshot | NOT MEASURED - no Points on the unit | dropped - swap: The three requests are not delivery units. Their stories carry the acceptance criteria. | 0 |
| CR01M46B00 | NOT MEASURED - not in the plan snapshot | NOT MEASURED - no Points on the unit | dropped - swap: The three requests are not delivery units. Their stories carry the acceptance criteria. | 0 |
| CR01M46B9P | NOT MEASURED - not in the plan snapshot | NOT MEASURED - no Points on the unit | dropped - swap: The three requests are not delivery units. Their stories carry the acceptance criteria. | 0 |
| US01M4FVPM | 8 | 8 | added - no reason recorded; delivered | 1 |
| US01M4FVNZ | 5 | 5 | added - no reason recorded; delivered | 1 |
| US01M4FVSQ | 8 | 8 | added - no reason recorded; delivered | 1 |

## Known issues handed over

1 open finding(s) raised in the run, 2 close gap(s), 0 carried unit(s)

| Issue | Priority | Detail |
| --- | --- | --- |
| checklist | STOP-SHIP | BG01M46XRK is ruled STOP-SHIP in the retro's carried-issues table |
| CR-01M4G3V7 | Medium | Prevent or retire lesson LC-003 (mechanism reaches no caller) |
| checklist | close gap | known-issues: Known issues carried, each with its stop-ship ruling - 1 unruled, 0 malformed row(s) |

## Sign-off

| Signed by | Date | Fingerprint signed |
| --- | --- | --- |
| Darren Benson | 2026-10-09T10:32:02Z | 6bd890d9f6633ca1 |

Signing records the principal, the date and this report's fingerprint against RUN-01M4FSND.

## Appendix

### Tokens by model

NOT MEASURED - the run carries no meter stamp and no session token baseline (consulted sdlc-studio/.local/run-state.json)

Delegated: NOT MEASURED - no delegated agent supplied a total, which is not the same fact as no work having been delegated.

### DORA

| Key | This run | Mapping | Elite band | Derived from |
| --- | --- | --- | --- | --- |
| Deployment frequency | 1 | a push to main IS the deployment in this trunk-based repository: there is no separate deploy step, and CI on that commit is what decides whether the change stood up; with no forge run data a deployment is counted as a commit on main inside the run window | on demand | git history - 1 commit(s) on main inside the run window |
| Lead time for changes | NOT MEASURED - no forge run data | the span from the run's first commit on main to its last - per-commit lead time is not derived, because the work is committed locally and pushed in batches | under a day | no commit and no push-triggered run inside the run window |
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
| LC-002 | criterion words outrun the fixture | active | 0 | 0 |
| LC-003 | mechanism reaches no caller | graduating (CR01M4G3V7) | 1 | 2 |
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
