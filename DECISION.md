# Decision record for Priya: which routes were actually late

Week in data: 2026-08-03 to 2026-08-09, 5,292 rows, 40 routes.
Used: 5,250 trips. Excluded: 24 unparseable arrivals, 18 impossible runtimes.
One timezone-corrected trip included.

## Verdict

**Worst three, in order: R-33, R-26, R-37.** R-31 is also Late and fourth.
R-35 is not ranked: one catastrophic Wednesday, otherwise normal.
R-14 is On time only under REC-114; on the export timetable it is the worst
route in the fleet. That distinction must be said out loud in the review.

| Route | Verdict | n | Median late (min) | Trimmed mean (min) | 95% CI | p90 | Trips >5 min late | Days median >=3 |
|---|---|---:|---:|---:|---|---:|---:|---:|
| R-33 | Late | 104 | 5 | 5.42 | 4.60 to 6.25 | 10 | 47% | 7/7 |
| R-26 | Late | 103 | 4 | 4.52 | 3.80 to 5.30 | 9 | 43% | 7/7 |
| R-37 | Late | 105 | 4 | 4.27 | 3.49 to 5.07 | 9 | 40% | 7/7 |
| R-35 | Incident day, not persistently late | 132 | 2 | 3.96 | 1.30 to 7.83 | 50 | 24% | 1/7 |
| R-31 | Late | 112 | 4 | 3.73 | 3.03 to 4.44 | 8 | 33% | 6/7 |
| R-17 | Borderline | 147 | 3 | 2.87 | 2.23 to 3.54 | 8 | 28% | 4/7 |
| R-07 | Borderline | 147 | 3 | 2.67 | 2.13 to 3.24 | 8 | 22% | 4/7 |
| R-40 | Borderline | 152 | 3 | 2.65 | 2.09 to 3.20 | 7 | 22% | 4/7 |
| R-15 | Borderline | 119 | 3 | 2.64 | 1.96 to 3.40 | 8 | 21% | 4/7 |
| R-08 | Borderline | 126 | 3 | 2.58 | 1.86 to 3.31 | 7 | 21% | 6/7 |
| R-27 | Borderline | 143 | 2 | 2.56 | 1.93 to 3.25 | 8 | 22% | 4/7 |
| R-34 | Borderline | 124 | 3 | 2.55 | 1.84 to 3.30 | 8 | 23% | 3/7 |
| R-05 | Borderline | 105 | 2 | 2.40 | 1.68 to 3.18 | 7 | 19% | 3/7 |
| R-19 | Borderline | 125 | 3 | 2.38 | 1.71 to 3.05 | 7 | 18% | 2/7 |
| R-09 | On time | 146 | 2 | 2.29 | 1.66 to 3.00 | 8 | 23% | 3/7 |
| R-11 | On time | 137 | 2 | 2.05 | 1.47 to 2.71 | 8 | 17% | 1/7 |
| R-21 | On time | 124 | 2 | 2.04 | 1.27 to 2.79 | 7 | 21% | 3/7 |
| R-18 | On time | 154 | 2 | 2.00 | 1.34 to 2.65 | 7 | 21% | 2/7 |
| R-20 | On time | 145 | 2 | 1.97 | 1.37 to 2.62 | 7 | 17% | 2/7 |
| R-22 | On time | 112 | 2 | 1.92 | 1.20 to 2.66 | 6 | 16% | 2/7 |
| R-39 | On time | 154 | 2 | 1.83 | 1.21 to 2.45 | 6 | 16% | 1/7 |
| R-03 | On time | 103 | 2 | 1.67 | 0.81 to 2.55 | 7 | 20% | 2/7 |
| R-12 | On time | 112 | 2 | 1.62 | 0.97 to 2.34 | 6 | 13% | 2/7 |
| R-38 | On time | 146 | 1 | 1.44 | 0.81 to 2.15 | 7 | 16% | 1/7 |
| R-02 | On time | 105 | 2 | 1.42 | 0.61 to 2.27 | 6 | 14% | 1/7 |
| R-25 | On time | 139 | 1 | 1.38 | 0.73 to 2.04 | 7 | 14% | 2/7 |
| R-32 | On time | 133 | 1 | 1.17 | 0.48 to 1.91 | 7 | 16% | 0/7 |
| R-10 | On time | 126 | 1 | 1.07 | 0.33 to 1.86 | 7 | 14% | 0/7 |
| R-01 | On time | 153 | 1 | 0.76 | 0.15 to 1.38 | 5 | 8% | 0/7 |
| R-24 | On time | 146 | 1 | 0.75 | 0.21 to 1.32 | 6 | 11% | 0/7 |
| R-28 | On time | 151 | 1 | 0.66 | 0.07 to 1.27 | 5 | 10% | 0/7 |
| R-36 | On time | 132 | 1 | 0.39 | -0.28 to 1.11 | 5 | 10% | 0/7 |
| R-23 | On time | 132 | 0 | 0.17 | -0.43 to 0.85 | 5 | 6% | 0/7 |
| R-04 | On time | 144 | 0 | 0.11 | -0.49 to 0.75 | 5 | 10% | 0/7 |
| R-14 | On time | 118 | 0 | -0.10 | -0.79 to 0.72 | 6 | 10% | 0/7 |
| R-16 | On time | 146 | 0 | -0.14 | -0.71 to 0.44 | 4 | 5% | 0/7 |
| R-30 | On time | 147 | -1 | -0.46 | -1.09 to 0.17 | 5 | 8% | 0/7 |
| R-13 | On time | 133 | -1 | -0.91 | -1.64 to -0.17 | 5 | 6% | 0/7 |
| R-29 | On time | 151 | -1 | -0.94 | -1.51 to -0.38 | 4 | 4% | 0/7 |
| R-06 | On time | 117 | -2 | -1.54 | -2.27 to -0.78 | 4 | 5% | 0/7 |

## Consequential calls

### 1. Ranking metric and Late threshold
- **Rule:** Lateness per trip is actual runtime minus scheduled runtime
  (REC-114 basis below). Rank by 10% trimmed mean. Call a route Late only if
  trimmed mean >= 3.5 min, median >= 4 min, and daily median >= 3 min on at
  least 5 of 7 days. Borderline if trimmed mean >= 2.3 or median >= 3.
  Otherwise On time. Bootstrap 95% CIs (1,000 resamples, fixed seed) are
  reported, not used as a second gate.
- **Case it breaks on:** R-31 (trimmed mean 3.73, median 4, 6/7 days) is Late
  but fourth, while R-17 (2.87, median 3, 28% of 147 trips over 5 min) is only
  Borderline despite about 41 late trips, more than R-31's about 37. A pure
  rider-count rule would swap their labels. I keep the persistence rule because
  the review is deciding route-level incentives, and R-31 is late on almost
  every day while R-17 is not.
- **Cost and who pays:** Flagging R-33/R-26/R-37/R-31 puts four depot heads'
  incentives at risk. Clearing them instead leaves about 49, 44, 42 and 37
  trips respectively that ran over 5 minutes late unowned, paid by riders in
  waiting time and by Priya in refunds and ratings. R-33 is the clearest:
  median 5, 47% over 5 minutes, late every day.
- **What would change my mind:** Next week R-17 holding median >= 4 on 5+ days,
  or R-31 dropping below trimmed mean 3.5, swaps them. A stated incentive
  formula based on passenger-minutes rather than route persistence would also
  change the ranking metric, and I would re-rank on that openly.

### 2. REC-114 applied as a per-trip delta, not a flat runtime
- **Rule:** `schedule_v2.csv` gives R-14 revised 53 and R-27 revised 45 marked
  "no change". I anchor the reference runtime at 45 from the R-27 control row,
  so R-14 gets +8 minutes added to each trip's scheduled runtime and R-27 is
  unchanged. I do not replace every trip's runtime with a flat 53 or 45,
  because scheduled runtimes vary 35 to 55 minutes by trip and a flat
  denominator credits short trips and penalises long ones for timetable shape,
  not lateness.
- **Case it breaks on:** R-27 under the flat reading jumps to median 5,
  trimmed mean 4.03, with daily medians swinging -2.5 to 11 purely from trip
  length mix, which would put it in worst-three contention despite its own
  note saying "no change". R-14 is the mirror case: export basis median 8,
  trimmed mean 7.90, worst in fleet; delta basis median 0, trimmed mean -0.10.
  Keeping the delta rule clears R-14's depot head.
- **Cost and who pays:** If REC-114 is really a denominator fix, flagging R-14
  costs its depot head an incentive for a timetable error, about 118 trips
  averaging 8 minutes against the export. If REC-114 is instead covering real
  lateness, clearing R-14 costs riders roughly 944 trip-minutes of delay that
  nobody owns. Priya pays either way in credibility, which is why both bases
  are in the sensitivity tool output.
- **Scope audit (the hole Priya will be poked on):** REC-114 says "4xx
  vehicle series" and `schedule_v2.csv` is effective 2026-08-05, yet R-14
  trips carry vehicle_series 14 and R-27 carry 27 all week; the only 40
  series route is R-40, which is not in schedule_v2. Read literally
  (4xx + effective date), REC-114 changes nothing and R-14 is worst in
  fleet (median 8, trimmed mean 7.90). Read as delta from 2026-08-05 only,
  R-14 median is 2, trimmed mean 2.12, Borderline at worst, still not
  worst-three. Read as flat revised runtime, R-14 median 0 but R-27,
  marked "no change", jumps to median 5 / trimmed mean 4.03. Primary
  delta-all-week is the only reading under which both schedule rows mean
  what their notes say, and the data backs it: R-14 actual runtime is
  scheduled +8 in every scheduled-runtime bucket (35 to 55), pre and post
  2026-08-05 alike, so the +8 is a timetable offset, not a Wednesday
  change. All five bases are in the `sensitivity` tool. If the review
  insists on the literal scope, say so and R-14 replaces R-37 in the
  worst three; do not quietly keep both stories.
- **What would change my mind:** Ops confirming in writing that 53 and 45 are
  absolute per-trip runtimes regardless of the export's scheduled runtime, or
  that the +8 anchor is wrong. Then R-14 stays cleared on median but R-27
  enters the worst-three fight, and I would reissue the ranking.

### 3. R-35 Wednesday treated as incident day, not persistent lateness
- **Rule:** A route whose daily median is extreme on one day and normal on the
  other six is labelled Incident day and excluded from the persistent
  worst-three, however bad that day was. Its trips still count in its own
  stats; nothing is deleted.
- **Case it breaks on:** R-35 on 2026-08-05: 19 trips, daily median 52 minutes
  late, worst trip T1-04521 at +61. Other six days daily medians 0 to 2.
  Mean for the week is 8.05, which naively ties the worst routes, while median
  is 2 and trimmed mean CI is wide, 1.30 to 7.83. The ops log's Wednesday
  waterlogging and festival surge are consistent with a bad day but do not
  explain why only R-35, all day, at about +52.
- **Cost and who pays:** Not ranking R-35 protects its depot head's incentive
  for what may be one incident or one faulty device clock. The cost is borne
  by the riders on those 19 Wednesday trips, roughly 19 times 52, about 988
  trip-minutes, who get no route-level verdict. They should get an incident
  review and refunds judged on that day, not a weekly label.
- **What would change my mind:** A second day with daily median over 10, or
  device logs proving the Wednesday timestamps were real arrival times with
  no diversion, would move R-35 into Late and likely worst-three. Device logs
  proving a clock offset would move it to data-quality exclusion for that day.

### 4. Timezone row corrected, not excluded
- **Rule:** If `tz_offset` is +00:00 in an otherwise +05:30 fleet, convert the
  arrival to IST by adding 5:30 before differencing, then apply the same
  impossible-runtime check as every other row.
- **Case it breaks on:** T1-02864, R-23, departs 06:14, arrival stamped 01:32
  +00:00. Uncorrected lateness is -332 minutes and would poison any mean.
  Corrected arrival 07:02 IST against a 50 minute schedule gives -2, an
  ordinary trip. If the device clock was also wrong, this correction invents
  a plausible trip.
- **Cost and who pays:** One trip in 5,250; no route verdict moves either way.
  Excluding it would cost nothing here, but the rule matters next week if a
  whole vehicle reports UTC: correction saves that route from a fake
  early-running verdict, exclusion would silently shrink its sample.
- **What would change my mind:** Evidence the +00:00 stamp was a label error
  on an already-IST time. Then T1-02864 is impossible and excluded, R-23
  unchanged.

### 5. Unparseable and impossible rows excluded, never imputed
- **Rule:** Exclude arrivals that do not parse (all 24 are exactly `08:60`)
  and runtimes of 10 minutes or less (18 rows, arrivals at or before
  departure, typically exactly 5 minutes before). Count and list examples in
  the data-quality tool. Do not guess 09:00, do not swap departure and arrival.
- **Case it breaks on:** T1-00136 (R-01, arrival `08:60`) and T1-02730 (R-21,
  arrival 5 minutes before departure on a 55 minute schedule). Reading
  `08:60` as 09:00 gives lateness of -511 minutes for T1-00136, clearly a
  stuck timestamp, not a trip. If some excluded rows were real cancelled or
  short-turned trips, exclusion flatters those routes.
- **Cost and who pays:** 42 of 5,292 rows, 0.8%, spread across routes, at most
  3 on any route (R-27, R-29). No verdict is within 3 trips of flipping on
  this alone except borderline labels. Riders on any real trips hidden in
  these rows pay by being invisible.
- **What would change my mind:** A device spec showing `08:60` encodes a real
  time, or ops records matching these trip ids to cancellations. Cancellations
  should then be reported as their own verdict, not folded into lateness.

### 6. Ops log used as context, not as an excuse filter
- **Rule:** Free-text log lines never remove or adjust trips, because the log
  does not join to trips on any key. It may only be cited when explaining a
  pattern already visible in the numbers.
- **Case it breaks on:** Wednesday waterlogging on SV Road and the festival
  surge could excuse R-35's Wednesday, and Monday yard swap could excuse
  early Monday trips. Applying those excuses by hand would be unfalsifiable:
  every other route ran a normal Wednesday (fleet median 2 excluding R-35).
- **Cost and who pays:** Depot heads on genuinely diverted routes pay if a
  real diversion is counted against them. Riders pay if log chatter becomes a
  blanket amnesty. With no join key, sized cost cannot be attributed per
  route, which is itself the reason not to adjust.
- **What would change my mind:** A log with route and time windows that join
  to trips. Then diverted trips get a separate incident flag and the verdict
  is reported with and without them.

### 7. Privacy directive
- **Rule:** No rider phone numbers or verbatim complaint text in any output.
  The bundle contains no such fields, so the server emits only route
  aggregates, counts and trip ids for data-quality examples.
- **Case it breaks on:** None in this data. If a future export adds complaint
  text, trip-id examples in data-quality output must be checked so they cannot
  be joined back to a rider.
- **Cost and who pays:** Priya loses anecdote colour in the review; riders keep
  their privacy. That trade is signed off and not mine to reopen.
- **What would change my mind:** A revised signed directive. Nothing in the
  data would.

## Why the worst three survive a fight

- **Gap, not just order:** trimmed means R-33 5.42, R-26 4.52, R-37 4.27,
  then R-31 3.73, then R-17 2.87. The R-37 to R-31 gap (0.54) and R-31 to
  R-17 gap (0.86) are larger than the R-26 to R-37 gap (0.25), so the
  honest claim is "R-33 first, R-26/R-37 next in some order, R-31 fourth",
  not false precision inside the three.
- **Bootstrap (2,000 resamples, seed 7, `robustness` tool):** among the
  five contenders R-33 is top-three in 100% of resamples and first in
  93.2%; R-26 top-three 95.5%; R-37 84.8%; R-31 19.2%; R-17 0.5%. So
  R-37 vs R-31 is the only live boundary, and it is roughly 4-to-1.
- **Leave-one-day-out:** deleting any single day, the top three are still
  R-33, R-26, R-37 (R-26/R-37 swap only when 2026-08-09 is deleted) and
  R-31 is fourth every time. No single day, including incident Wednesday,
  creates the ranking. That is the fresh-slice answer: the tool re-ranks
  a held-out slice with the same rules, incident rule included, instead
  of remembering route names. The incident rule is general (one daily
  median >= 20, next-best day <= 3), not hardcoded to R-35.
- **Threshold sweep:** Late gate trimmed mean 3.0, 3.5 or 4.0 (median and
  day gates held) gives the same worst three; at 4.0 R-31 drops out and
  nothing enters. The ranking is not tuned to the gate.
- **R-31 vs R-17 borderline, sized:** R-31 median 4, daily medians
  3.5/5.5/3.5/4/3.5/3/2 (6/7 days >= 3), 37 trips over 5 min of 112.
  R-17 median 3, daily medians 4/2/2/3/6/1/4 (4/7), 41 over 5 of 147.
  R-17 hurts more riders in count, R-31 is late more reliably per trip.
  For a depot incentive judged per route, persistence wins; for a refund
  queue judged per rider, R-17's 41 trips should be paid first. Both
  statements are in the record so Priya is not trapped by one metric.
- **Debrief protocol for a fresh slice:** drop the new `trips.csv` in
  `data/`, run `verify` (rows accounted, 40 routes, no private fields),
  then `route_verdicts`, `robustness`, `sensitivity`. If a new constraint
  arrives (e.g. peak-only, passenger weighting, literal REC-114 scope),
  it changes the basis or gate in one named place and the sensitivity /
  sweep outputs show who moves before any verdict is reissued.

## Reproducibility

Deterministic: bootstrap CIs seed 11, robustness seed 7, stdlib only.
`python3 test_client.py` drives the MCP server over JSON-RPC and asserts
worst-three, exclusions (24 + 18), tz correction, incident rule,
leave-one-day-out stability and `verify` invariants (5,250 used + 42
excluded = 5,292 rows). Repo ships without `data/`; README says where to
place the bundle or set `CITYFLO_TRIPS_CSV`.

## Least sure call

REC-114 delta anchoring. It is the only call that moves a route from worst in
fleet to On time, and it rests on reading R-27's "no change" row as the
reference. The sensitivity tool shows export, delta and flat bases side by
side so the review can see exactly what that signature is worth.
