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

def _trips_path():
    # Repo ships without data/ (bundle is Cityflo's). Accept, in order:
    # $CITYFLO_TRIPS_CSV, ./data/trips.csv, ./trips.csv next to this file.
    candidates = [os.environ.get("CITYFLO_TRIPS_CSV"),
                  os.path.join(BASE, "data", "trips.csv"),
                  os.path.join(BASE, "trips.csv")]
    for c in candidates:
        if c and os.path.exists(c):
            return c
    raise FileNotFoundError(
        "trips.csv not found: put the bundle file at data/trips.csv "
        "(or ./trips.csv), or set CITYFLO_TRIPS_CSV=/path/to/trips.csv")

def _load():
    with open(_trips_path(), newline="") as f:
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
    eff = row["scheduled_departure"][:10] >= "2026-08-05"
    if basis in ("primary", "delta") and row["route"] in REVISED:
        sched += REVISED[row["route"]] - REFERENCE_RUNTIME
    elif basis == "delta_effective" and row["route"] in REVISED and eff:
        sched += REVISED[row["route"]] - REFERENCE_RUNTIME
    elif basis == "flat" and row["route"] in REVISED:
        sched = REVISED[row["route"]]
    elif (basis == "literal_4xx_effective" and row["route"] in REVISED
          and row["vehicle_series"].startswith("4") and eff):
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
    # General incident rule (not route-hardcoded): one extreme day,
    # normal other days. R-35 is the only route it fires on this week.
    dm = sorted(s["daily_median_min"], reverse=True)
    if dm and dm[0] >= 20 and (len(dm) < 2 or dm[1] <= 3):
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
    for basis in ("primary", "export", "flat", "delta_effective",
                  "literal_4xx_effective"):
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


def _values(route, exclude_day=None, rows=None):
    out = []
    for r in (rows if rows is not None else _load()):
        if r["route"] != route:
            continue
        if exclude_day and r["scheduled_departure"][:10] == exclude_day:
            continue
        late, _ = _lateness(r)
        if late is not None:
            out.append(late)
    return out

def robustness(reps=2000, seed=7):
    """Debrief / fresh-slice defence: leave-one-day-out ranking,
    bootstrap top-three stability among contenders, threshold sweep.
    Deterministic (fixed seed). Incident-day routes excluded from the
    persistent ranking in every slice, same rule as the verdict."""
    rows = _load()
    days = sorted({r["scheduled_departure"][:10] for r in rows})
    stats, _, _ = route_stats("primary")
    incident = [s["route"] for s in stats
                if verdict(s).startswith("Incident")]
    routes = [s["route"] for s in stats if s["route"] not in incident]
    lodo = {}
    for d in days:
        scored = sorted(((round(_trimmed_mean(_values(rt, d, rows)), 2), rt)
                         for rt in routes), reverse=True)
        lodo[d] = [rt for _, rt in scored[:4]]
    contenders = ["R-33", "R-26", "R-37", "R-31", "R-17"]
    data = {rt: _values(rt, rows=rows) for rt in contenders}
    rng = random.Random(seed); first = Counter(); top3 = Counter()
    for _ in range(reps):
        scores = {rt: _trimmed_mean([rng.choice(data[rt])
                                     for _ in data[rt]]) for rt in contenders}
        order = sorted(scores, key=scores.get, reverse=True)
        first[order[0]] += 1
        for rt in order[:3]:
            top3[rt] += 1
    sweep = {}
    for gate in (3.0, 3.5, 4.0):
        sweep[str(gate)] = [s["route"] for s in sorted(
            stats, key=lambda x: -x["trimmed_mean_min"])
            if s["route"] not in incident
            and s["trimmed_mean_min"] >= gate and s["median_min"] >= 4
            and s["days_median_at_least_3"] >= 5]
    return {"incident_excluded": incident,
            "leave_one_day_out_top4": lodo,
            "bootstrap_reps": reps, "bootstrap_seed": seed,
            "bootstrap_first_share": {k: round(v / reps, 3)
                                      for k, v in first.items()},
            "bootstrap_top3_share": {k: round(v / reps, 3)
                                     for k, v in top3.items()},
            "late_gate_trimmed_mean_sweep": sweep}

def verify():
    """Reproducibility invariants a stranger can re-run."""
    rows = _load(); stats, excluded, total = route_stats("primary")
    used = sum(s["n_used"] for s in stats)
    checks = {
        "rows_accounted": used + sum(excluded.values()) == total,
        "routes": len(stats),
        "worst_three": verdicts()["worst_three"],
        "incident_routes": [s["route"] for s in stats
                            if verdict(s).startswith("Incident")],
        "no_private_fields": not any(
            k in rows[0] for k in ("phone", "complaint", "rider")),
        "deterministic_ci_seed": 11,
    }
    checks["all_passed"] = bool(checks["rows_accounted"]
                                and checks["routes"] == 40
                                and checks["no_private_fields"])
    return checks
