# Sprint Report: RUN-01M4B28Q

## Goal

The lens validates as a 6.1 project and reads a 6.1 workspace from one vocabulary.

**Verdict: Judged achieved** - The workspace validates on 6.1 and a synced 6.1 project is read from one vocabulary.

> **Run:** 2026-10-07T11:45:09Z to 2026-10-07T16:53:59Z (5.1h)
> **Verified on:** e3f386651d0bbd22b936423210e1bce13da79a40   **Fingerprint:** 7a54804c5c4fa857

## Estimates

How far the plan's forecast was from what the run took. Points are compared over the
delivered units; minutes over the units' own measured minutes, summed over the units that also
carry a forecast; tokens over the whole run. The run's wall-clock span stands on its own
line with no ratio. Ratio is actual over forecast.

| Measure | Forecast | Actual | Ratio | Over |
| --- | --- | --- | --- | --- |
| Points | 41 | 41 | 1.0x | 11 of 11 delivered unit(s) |
| Minutes | NOT MEASURED - the plan recorded no minute forecast for any unit | NOT MEASURED - no unit carries both a forecast and a measured time | NOT MEASURED - needs both a forecast and an actual | the whole run: forecast over 0 of 11 unit(s) planned or added and not dropped; no unit carries both a forecast and a measured time |
| Wall-clock span | not forecast | 308.8 | no ratio | the run's minutes, start to end, so waiting counts; the forecast is active work, so the two are not compared |
| Tokens | 1,025,000 | NOT MEASURED - the run carries no meter stamp and no session token baseline | NOT MEASURED - withheld - no delegated spend was supplied, so the actual is the main-thread meter alone, which cannot see a delegated agent's spend; each lane records its builder's total with `sprint lane return --tokens N` | the whole run: forecast over 11 of 11 unit(s) planned or added and not dropped; actual is the run meter, a lower bound |

Each cell names its source. A figure labelled agent minutes or agent tokens sums the agent
totals tagged to that unit; an unlabelled one is measured over the unit's own open span. The
actual on the Minutes row above sums these minutes over the units that also carry a forecast;
spans of units open at the same time overlap, so that sum can exceed the wall-clock span.

| Unit | Forecast minutes | Minutes | Forecast tokens | Tokens |
| --- | --- | --- | --- | --- |
| BG01M46B27 | NOT MEASURED - not in the plan | 174.1 | 25,000 | NOT MEASURED - not recorded on its In Progress span |
| US01M4AP49 | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4AP49 --delegated-minutes M` | 50,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4AP49 --delegated-minutes M` |
| US01M4APFW | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APFW --delegated-minutes M` | 50,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APFW --delegated-minutes M` |
| US01M4APE2 | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APE2 --delegated-minutes M` | 75,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APE2 --delegated-minutes M` |
| US01M4APFD | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APFD --delegated-minutes M` | 75,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APFD --delegated-minutes M` |
| US01M4AP74 | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4AP74 --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4AP74 --delegated-minutes M` |
| US01M4APC2 | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APC2 --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APC2 --delegated-minutes M` |
| US01M4APFQ | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APFQ --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APFQ --delegated-minutes M` |
| US01M4APDJ | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APDJ --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APDJ --delegated-minutes M` |
| US01M4APH4 | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APH4 --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APH4 --delegated-minutes M` |
| US01M4APNS | NOT MEASURED - not in the plan | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APNS --delegated-minutes M` | 125,000 | NOT MEASURED - no In Progress span and no agent total tagged to it - record one with `retro.py accuracy --delegated-tokens N --delegated-unit US01M4APNS --delegated-minutes M` |

## Delivered to plan

| Measure | Units | Points |
| --- | --- | --- |
| Planned | 11 | 41 |
| Delivered of the plan | 11 | 41 |
| Added mid-run and delivered | 0 of 0 added | 0 |
| Dropped | 0 | 0 |
| Carried undelivered | 0 | 0 |

Points here are the sizes the plan recorded: a unit resized since keeps its planned size and
shows its current size below, and an added unit is sized when it is added. Added units are work
outside the plan and are never counted as delivering it. Points delivered at their current
size, plan and added together: 41.

| Unit | Planned points | Points | Outcome | Review rounds |
| --- | --- | --- | --- | --- |
| BG01M46B27 | 1 | 1 | delivered | 1 |
| US01M4AP49 | 2 | 2 | delivered | 1 |
| US01M4APFW | 2 | 2 | delivered | 1 |
| US01M4APE2 | 3 | 3 | delivered | 1 |
| US01M4APFD | 3 | 3 | delivered | 1 |
| US01M4AP74 | 5 | 5 | delivered | 1 |
| US01M4APC2 | 5 | 5 | delivered | 1 |
| US01M4APFQ | 5 | 5 | delivered | 1 |
| US01M4APDJ | 5 | 5 | delivered | 1 |
| US01M4APH4 | 5 | 5 | delivered | 1 |
| US01M4APNS | 5 | 5 | delivered | 1 |

## Known issues handed over

0 open finding(s) raised in the run, 0 close gap(s), 0 carried unit(s)

No open finding, close gap or carried unit is recorded.

## Sign-off

| Signed by | Date | Fingerprint signed |
| --- | --- | --- |
| Darren Benson | 2026-10-07T16:54:26Z | 7a54804c5c4fa857 |

Signing records the principal, the date and this report's fingerprint against RUN-01M4B28Q.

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
precedent; the operator ruled 26 time(s).

### Waivers in force

26 gate(s) were not holding when this page was derived

- **D0001** - rule:engagement-floor:bg-01kx8b04 (2026-10-07T12:50:31+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0002** - rule:engagement-floor:bg-01kx8b82 (2026-10-07T12:50:34+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0003** - rule:engagement-floor:bg-01kx8be8 (2026-10-07T12:50:36+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0004** - rule:engagement-floor:bg-01kx8bfp (2026-10-07T12:50:39+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0005** - rule:engagement-floor:bg-01kx8bjy (2026-10-07T12:50:42+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0006** - rule:engagement-floor:bg-01kx8by1 (2026-10-07T12:50:44+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0007** - rule:engagement-floor:bg-01kx95az (2026-10-07T12:50:47+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0008** - rule:engagement-floor:bg-01kx95cr (2026-10-07T12:50:50+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0009** - rule:engagement-floor:bg-01kx95db (2026-10-07T12:50:52+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0010** - rule:engagement-floor:bg-01kx95qp (2026-10-07T12:50:55+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0011** - rule:engagement-floor:bg-01kx95wx (2026-10-07T12:50:58+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0012** - rule:engagement-floor:bg-01kxarhj (2026-10-07T12:51:01+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0013** - rule:engagement-floor:bg-01kxb3qf (2026-10-07T12:51:04+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0014** - rule:engagement-floor:bg01kx8b04 (2026-10-07T12:51:51+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0015** - rule:engagement-floor:bg01kx8b82 (2026-10-07T12:52:14+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0016** - rule:engagement-floor:bg01kx8be8 (2026-10-07T12:52:17+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0017** - rule:engagement-floor:bg01kx8bfp (2026-10-07T12:52:20+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0018** - rule:engagement-floor:bg01kx8bjy (2026-10-07T12:52:23+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0019** - rule:engagement-floor:bg01kx8by1 (2026-10-07T12:52:26+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0020** - rule:engagement-floor:bg01kx95az (2026-10-07T12:52:28+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0021** - rule:engagement-floor:bg01kx95cr (2026-10-07T12:52:31+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0022** - rule:engagement-floor:bg01kx95db (2026-10-07T12:52:34+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0023** - rule:engagement-floor:bg01kx95qp (2026-10-07T12:52:37+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0024** - rule:engagement-floor:bg01kx95wx (2026-10-07T12:52:39+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0025** - rule:engagement-floor:bg01kxarhj (2026-10-07T12:52:42+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]
- **D0026** - rule:engagement-floor:bg01kxb3qf (2026-10-07T12:52:45+01:00): Shipped in the v3 era before the engagement floor existed. The id is a ULID, so engagement_floor.adopt_after cannot grandfather it. Darren Benson chose one waiver per bug on 2026-10-07 so the floor stays on for every bug filed after these. [kind: deliberate] [authorised by: Darren Benson]

### Lessons

8 lesson class(es) in force at this close.

| Lesson | Class | State | Hits this run | Hits in total |
| --- | --- | --- | --- | --- |
| LC-001 | mutant never applied | active | 0 | 0 |
| LC-002 | criterion words outrun the fixture | active | 0 | 0 |
| LC-003 | mechanism reaches no caller | active | 1 | 1 |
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
