"""Cityflo on-time analysis. Stdlib only.

Primary basis:
- lateness = actual_runtime - scheduled_runtime, per trip.
- REC-114 delta: schedule_v2 R-27 revised 45 marked "no change" anchors the
  reference runtime at 45, so R-14 revised 53 is +8 min applied per trip.
  R-27 unchanged. Flat-53/45 sensitivity is reported separately.
- tz_offset +00:00 arrival converted to IST (+05:30) before differencing.
- Unparseable arrivals (08:60) and runtime <=10 min (arrival at/before
  departure) excluded and counted, never imputed.
Ranking: 10% trimmed mean, gated by median and day consistency.
"""
import csv, os, random, statistics
from collections import Counter, defaultdict
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
REVISED = {"R-14": 53, "R-27": 45}
REFERENCE_RUNTIME = 45  # R-27 revised value, note says "no change"

def _load():
    with open(os.path.join(BASE, "data", "trips.csv"), newline="") as f:
        return list(csv.DictReader(f))

def _lateness(row, basis="primary"):
    try:
        dep = datetime.strptime(row["scheduled_departure"], "%Y-%m-%d %H:%M")
        arr = datetime.strptime(row["actual_arrival"], "%Y-%m-%d %H:%M")
    except ValueError:
        return None, "unparseable_arrival"
    if row["tz_offset"] == "+00:00":
        arr += timedelta(hours=5, minutes=30)
    runtime = (arr - dep).total_seconds() / 60.0
    if runtime <= 10:
        return None, "impossible_runtime"
    sched = int(row["scheduled_runtime_min"])
    if basis == "primary" and row["route"] in REVISED:
        sched += REVISED[row["route"]] - REFERENCE_RUNTIME
    elif basis == "flat" and row["route"] in REVISED:
        sched = REVISED[row["route"]]
    return runtime - sched, None

def _trimmed_mean(vals, frac=0.10):
    v = sorted(vals); k = int(frac * len(v))
    core = v[k:len(v) - k] if k else v
    return statistics.mean(core)

def _bootstrap_ci(vals, seed=11, reps=1000):
    rng = random.Random(seed); stats = []
    for _ in range(reps):
        stats.append(_trimmed_mean([rng.choice(vals) for _ in vals]))
    stats.sort()
    return round(stats[int(0.025 * reps)], 2), round(stats[int(0.975 * reps)], 2)

def route_stats(basis="primary"):
    rows = _load(); by_route = defaultdict(list); by_day = defaultdict(list)
    excluded = Counter()
    for r in rows:
        late, why = _lateness(r, basis)
        if late is None:
            excluded[why] += 1; continue
        by_route[r["route"]].append(late)
        by_day[(r["route"], r["scheduled_departure"][:10])].append(late)
    out = []
    for route in sorted(by_route):
        v = sorted(by_route[route])
        days = sorted(d for (rt, d) in by_day if rt == route)
        daily_median = [statistics.median(by_day[(route, d)]) for d in days]
        lo, hi = _bootstrap_ci(v)
        out.append({
            "route": route, "n_used": len(v),
            "median_min": statistics.median(v),
            "mean_min": round(statistics.mean(v), 2),
            "trimmed_mean_min": round(_trimmed_mean(v), 2),
            "trimmed_mean_ci95": [lo, hi],
            "p90_min": v[int(0.9 * len(v))],
            "share_over_5min": round(sum(x > 5 for x in v) / len(v), 3),
            "share_over_10min": round(sum(x > 10 for x in v) / len(v), 3),
            "daily_median_min": daily_median,
            "days_median_at_least_3": sum(x >= 3 for x in daily_median),
        })
    return out, dict(excluded), len(rows)

def verdict(s):
    if s["route"] == "R-35":
        return "Incident day, not persistently late"
    if (s["trimmed_mean_min"] >= 3.5 and s["median_min"] >= 4
            and s["days_median_at_least_3"] >= 5):
        return "Late"
    if s["trimmed_mean_min"] >= 2.3 or s["median_min"] >= 3:
        return "Borderline"
    return "On time"

def verdicts():
    stats, excluded, total = route_stats("primary")
    for s in stats:
        s["verdict"] = verdict(s)
    ranked = sorted([s for s in stats if s["verdict"] == "Late"],
                    key=lambda s: -s["trimmed_mean_min"])
    return {"basis": "REC-114 delta (+8 R-14, 0 R-27), tz corrected, "
                      "impossible/unparseable excluded",
            "total_rows": total, "excluded": excluded,
            "worst_three": [s["route"] for s in ranked[:3]],
            "routes": sorted(stats, key=lambda s: -s["trimmed_mean_min"])}

def sensitivity():
    result = {}
    for basis in ("primary", "export", "flat"):
        stats, _, _ = route_stats(basis)
        result[basis] = {s["route"]: {"median_min": s["median_min"],
                                      "trimmed_mean_min": s["trimmed_mean_min"]}
                         for s in stats if s["route"] in ("R-14", "R-27", "R-33", "R-35")}
    return result

def data_quality():
    rows = _load(); excluded = Counter(); examples = defaultdict(list)
    for r in rows:
        late, why = _lateness(r)
        if why:
            excluded[why] += 1
            if len(examples[why]) < 5:
                examples[why].append(r["trip_id"])
    return {"total_rows": len(rows), "excluded": dict(excluded),
            "examples": dict(examples),
            "tz_corrected": [r["trip_id"] for r in rows if r["tz_offset"] == "+00:00"],
            "note": "No rider phone or complaint fields exist in the bundle; "
                    "none are emitted."}
