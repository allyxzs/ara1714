"""Core of ARA 1714 Olympic Lifting Notebook.

A local notebook for snatch and clean-and-jerk technique and load:
best lifts and total, make rate, volume, intensity zones, technique
phase averages, recurring faults, plate loading, warm-up ramps and
competition attempt suggestions. Pure standard library, deterministic.
"""
import math
from collections import Counter
from datetime import date

LIFTS = {"snatch", "clean_jerk", "power_snatch", "power_clean",
         "clean", "jerk", "front_squat", "back_squat"}
PHASES = ["setup", "pull", "turnover", "catch", "recovery"]
FAULTS = {"early_arm_bend", "bar_away", "slow_turnover", "soft_catch",
          "forward_jump", "press_out", "shallow_dip", "split_short",
          "heels_lift", "hips_rise_early"}
PLATES = [25.0, 20.0, 15.0, 10.0, 5.0, 2.5, 2.0, 1.5, 1.25, 1.0, 0.5]  # incl. change plates
BARS = {20.0, 15.0}


def _num(value, field):
    try:
        return float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{field} must be a number")


def validate(entries):
    if not entries:
        raise ValueError("no entries")
    for e in entries:
        try:
            date.fromisoformat(str(e["date"]))
        except (KeyError, ValueError):
            raise ValueError(f"bad date: {e.get('date')!r} (want YYYY-MM-DD)")
        if e.get("lift") not in LIFTS:
            raise ValueError(f"unknown lift: {e.get('lift')}")
        w = _num(e.get("weight_kg"), "weight_kg")
        if not 0 < w <= 400:
            raise ValueError("weight_kg must be in (0, 400]")
        for field, lo, hi in (("reps", 1, 10), ("sets", 1, 12)):
            v = e.get(field, 1)
            if int(v) != v or not lo <= v <= hi:
                raise ValueError(f"{field} must be an integer in [{lo}, {hi}]")
        if e.get("rpe") is not None and not 1 <= _num(e["rpe"], "rpe") <= 10:
            raise ValueError("rpe must be in [1, 10]")
        tech = e.get("technique") or {}
        for phase, score in tech.items():
            if phase not in PHASES:
                raise ValueError(f"unknown technique phase: {phase}")
            if not 1 <= _num(score, phase) <= 5:
                raise ValueError(f"technique {phase} must be in [1, 5]")
        for fault in e.get("faults") or []:
            if fault not in FAULTS:
                raise ValueError(f"unknown fault: {fault}")


def plate_load(weight_kg, bar_kg=20.0):
    """Greedy plate breakdown per side for a loadable total."""
    weight, bar = _num(weight_kg, "weight_kg"), _num(bar_kg, "bar_kg")
    if bar not in BARS:
        raise ValueError("bar_kg must be 20 (men) or 15 (women)")
    if weight < bar:
        raise ValueError("weight_kg is below the bar")
    per_side = (weight - bar) / 2.0
    plates, rest = [], round(per_side, 4)
    for plate in PLATES:
        while rest >= plate - 1e-9:
            plates.append(plate)
            rest = round(rest - plate, 4)
    if rest > 1e-9:
        raise ValueError(f"{weight} kg is not loadable with standard plates "
                         f"(use 1 kg total increments)")
    return {"weight_kg": weight, "bar_kg": bar, "per_side_kg": per_side,
            "plates_per_side": plates}


def warmup_ramp(target_kg, bar_kg=20.0):
    """Deterministic warm-up steps up to the target, in 1 kg increments."""
    target = _num(target_kg, "target_kg")
    plate_load(target, bar_kg)  # validates bar and loadability
    steps = []
    for pct in (0, 40, 55, 70, 80, 88, 94, 100):
        load = bar_kg if pct == 0 else max(bar_kg, round(target * pct / 100.0))
        if pct == 100:
            load = target
        if load <= target and (not steps or load > steps[-1]["weight_kg"]):
            steps.append({"pct": round(load / target * 100), "weight_kg": load,
                          "plates_per_side": plate_load(load, bar_kg)["plates_per_side"]})
    return steps


def attempt_plan(best_kg, make_rate_pct):
    """Opener / second / third suggestions from a best and make rate."""
    best = _num(best_kg, "best_kg")
    if best <= 0:
        raise ValueError("best_kg must be positive")
    opener_pct = 92 if make_rate_pct >= 80 else 89 if make_rate_pct >= 65 else 86
    third_pct = 101 if make_rate_pct >= 85 else 100 if make_rate_pct >= 65 else 97
    plan = []
    for label, pct in (("opener", opener_pct), ("second", 96), ("third", third_pct)):
        plan.append({"attempt": label, "pct": pct,
                     "weight_kg": max(1, round(best * pct / 100.0))})
    return plan


def analyze(entries, bodyweight_kg=73.0):
    validate(entries)
    bw = _num(bodyweight_kg, "bodyweight_kg")
    if not 30 <= bw <= 250:
        raise ValueError("bodyweight_kg must be in [30, 250]")
    ordered = sorted(entries, key=lambda e: (e["date"], e["lift"], -float(e["weight_kg"])))

    best = {}
    for e in ordered:
        if e.get("made", True):
            lift = e["lift"]
            best[lift] = max(best.get(lift, 0.0), float(e["weight_kg"]))
    total = (best["snatch"] + best["clean_jerk"]
             if "snatch" in best and "clean_jerk" in best else None)

    attempts = sum(int(e.get("sets", 1)) * int(e.get("reps", 1)) for e in ordered)
    made = sum(int(e.get("sets", 1)) * int(e.get("reps", 1))
               for e in ordered if e.get("made", True))
    make_rate = round(made / attempts * 100, 1) if attempts else 0.0
    volume = round(sum(float(e["weight_kg"]) * int(e.get("sets", 1)) *
                       int(e.get("reps", 1)) for e in ordered), 1)

    zones = {"under_70": 0, "70_80": 0, "80_90": 0, "90_plus": 0}
    for e in ordered:
        ref = best.get(e["lift"])
        if not ref:
            continue
        pct = float(e["weight_kg"]) / ref * 100
        key = ("under_70" if pct < 70 else "70_80" if pct < 80
               else "80_90" if pct < 90 else "90_plus")
        zones[key] += int(e.get("sets", 1)) * int(e.get("reps", 1))

    technique = {}
    for phase in PHASES:
        scores = [float(e["technique"][phase]) for e in ordered
                  if (e.get("technique") or {}).get(phase) is not None]
        technique[phase] = round(sum(scores) / len(scores), 2) if scores else None
    scored = {p: v for p, v in technique.items() if v is not None}
    weakest = min(scored, key=scored.get) if scored else None

    faults = dict(Counter(f for e in ordered for f in (e.get("faults") or []))
                  .most_common())

    progression, running = [], {}
    for e in ordered:
        if e["lift"] in ("snatch", "clean_jerk") and e.get("made", True):
            w = float(e["weight_kg"])
            if w > running.get(e["lift"], 0.0):
                running[e["lift"]] = w
                progression.append({"date": e["date"], "lift": e["lift"],
                                    "weight_kg": w})

    sessions = sorted({e["date"] for e in ordered})
    rpes = [float(e["rpe"]) for e in ordered if e.get("rpe") is not None]
    return {
        "agent": "ara1714", "date": "2026-12-18",
        "bodyweight_kg": bw, "entries": len(ordered), "sessions": len(sessions),
        "best_kg": dict(sorted(best.items())),
        "total_kg": total,
        "total_per_bodyweight": round(total / bw, 2) if total else None,
        "attempts": attempts, "made": made, "make_rate_pct": make_rate,
        "volume_kg": volume, "zones_reps": zones,
        "technique_avg": technique, "weakest_phase": weakest,
        "faults": faults, "pr_progression": progression,
        "attempt_plan": {lift: attempt_plan(best[lift], make_rate)
                         for lift in ("snatch", "clean_jerk") if lift in best},
        "avg_rpe": round(sum(rpes) / len(rpes), 1) if rpes else None,
        "log": ordered,
    }


def demo_entries():
    """Fixed fictional training block (deterministic, offline)."""
    def e(d, lift, w, reps=1, sets=1, made=True, rpe=8, tech=None, faults=None):
        return {"date": d, "lift": lift, "weight_kg": w, "reps": reps,
                "sets": sets, "made": made, "rpe": rpe,
                "technique": tech or {}, "faults": faults or []}
    t = lambda a, b, c, d, f: dict(zip(PHASES, (a, b, c, d, f)))
    return [
        e("2026-11-24", "snatch", 78, reps=2, sets=3, rpe=7, tech=t(4, 4, 3, 4, 4)),
        e("2026-11-24", "clean_jerk", 98, reps=2, sets=3, rpe=7, tech=t(4, 4, 4, 3, 4),
          faults=["shallow_dip"]),
        e("2026-11-27", "snatch", 86, sets=4, rpe=8, tech=t(4, 3, 3, 3, 4),
          faults=["bar_away", "early_arm_bend"]),
        e("2026-11-27", "front_squat", 118, reps=3, sets=4, rpe=8, tech=t(5, 4, 4, 4, 4)),
        e("2026-12-01", "snatch", 90, sets=3, rpe=8, tech=t(4, 4, 3, 4, 4),
          faults=["slow_turnover"]),
        e("2026-12-01", "clean_jerk", 108, sets=3, rpe=8, tech=t(4, 4, 4, 3, 3),
          faults=["split_short"]),
        e("2026-12-04", "power_snatch", 74, reps=2, sets=4, rpe=7, tech=t(4, 4, 4, 4, 5)),
        e("2026-12-04", "jerk", 112, sets=3, rpe=8, tech=t(4, 4, 4, 4, 3),
          faults=["press_out", "shallow_dip"]),
        e("2026-12-08", "snatch", 94, sets=2, rpe=9, tech=t(5, 4, 4, 4, 4)),
        e("2026-12-08", "snatch", 97, made=False, rpe=10, tech=t(4, 3, 2, 2, 3),
          faults=["bar_away", "forward_jump"]),
        e("2026-12-11", "clean_jerk", 116, sets=2, rpe=9, tech=t(4, 4, 4, 4, 4)),
        e("2026-12-11", "clean_jerk", 120, made=False, rpe=10, tech=t(4, 4, 3, 3, 2),
          faults=["split_short", "press_out"]),
        e("2026-12-15", "snatch", 96, rpe=9, tech=t(5, 5, 4, 5, 5)),
        e("2026-12-15", "clean_jerk", 119, rpe=9, tech=t(5, 4, 4, 4, 4)),
    ]


def chart_svg(entries):
    """Best snatch / clean-and-jerk per session, deterministic SVG."""
    s = analyze(entries)
    by_date = {}
    for e in s["log"]:
        if e["lift"] in ("snatch", "clean_jerk") and e.get("made", True):
            slot = by_date.setdefault(e["date"], {})
            slot[e["lift"]] = max(slot.get(e["lift"], 0.0), float(e["weight_kg"]))
    dates = sorted(by_date)
    top = max([v for slot in by_date.values() for v in slot.values()] + [1]) * 1.15
    def xy(i, w):
        x = 90 + (i * 680 / max(1, len(dates) - 1) if len(dates) > 1 else 340)
        return x, 400 - w / top * 300
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 470" role="img" '
           'aria-label="Best snatch and clean and jerk per session">',
           '<rect width="880" height="470" fill="#150d2b"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" '
           'fill="#f3efff">ARA 1714 — Best lifts per session (kg)</text>']
    for lift, color, label in (("snatch", "#a78bfa", "Snatch"),
                               ("clean_jerk", "#f0abfc", "Clean &amp; jerk")):
        pts = [(i, by_date[d][lift]) for i, d in enumerate(dates) if lift in by_date[d]]
        line = " ".join(f"{xy(i, w)[0]:.1f},{xy(i, w)[1]:.1f}" for i, w in pts)
        out.append(f'<polyline points="{line}" fill="none" stroke="{color}" '
                   f'stroke-width="5" stroke-linejoin="round"/>')
        for i, w in pts:
            x, y = xy(i, w)
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{color}" '
                       f'stroke="#ffffff" stroke-width="2"/>')
            out.append(f'<text x="{x-14:.1f}" y="{y-16:.1f}" font-family="monospace" '
                       f'font-size="14" fill="{color}">{w:.0f}</text>')
        out.append(f'<text x="{640 if lift == "snatch" else 640}" '
                   f'y="{70 if lift == "snatch" else 94}" font-family="monospace" '
                   f'font-size="15" fill="{color}">— {label}</text>')
    for i, d in enumerate(dates):
        x, _ = xy(i, 0)
        out.append(f'<text x="{x-34:.1f}" y="436" font-family="monospace" '
                   f'font-size="13" fill="#c4b5fd">{d[5:]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
