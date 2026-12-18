import argparse, json, sys
from .core import analyze, chart_svg, demo_entries, plate_load, warmup_ramp
from .server import serve

TITLES = {"en": "ARA 1714 — Olympic Lifting Notebook (demo, 2026-12-18)",
          "pt": "ARA 1714 — Caderno de Levantamento Olímpico (demo, 2026-12-18)",
          "es": "ARA 1714 — Cuaderno de Halterofilia Olímpica (demo, 2026-12-18)"}
LABELS = {
    "en": ("best", "total", "make rate", "volume", "weakest phase", "faults", "attempts"),
    "pt": ("melhores", "total", "acertos", "volume", "fase mais fraca", "falhas", "tentativas"),
    "es": ("mejores", "total", "aciertos", "volumen", "fase más débil", "fallos", "intentos"),
}


def show(s, lang="en"):
    best, total, rate, vol, weak, faults, attempts = LABELS.get(lang, LABELS["en"])
    print(TITLES.get(lang, TITLES["en"]))
    for e in s["log"]:
        mark = "ok " if e.get("made", True) else "MISS"
        print(f"- {e['date']} {e['lift']:<12} {float(e['weight_kg']):>6.0f} kg "
              f"{e.get('sets', 1)}x{e.get('reps', 1)} {mark} RPE {e.get('rpe', '-')}")
    print(f"{best}: " + ", ".join(f"{k} {v:.0f} kg" for k, v in s["best_kg"].items()))
    print(f"{total} {s['total_kg']:.0f} kg ({s['total_per_bodyweight']}x BW) · "
          f"{rate} {s['make_rate_pct']}% ({s['made']}/{s['attempts']}) · "
          f"{vol} {s['volume_kg']:.0f} kg · {weak}: {s['weakest_phase']}")
    print(f"{faults}: " + ", ".join(f"{k} x{v}" for k, v in s["faults"].items()))
    for lift, plan in s["attempt_plan"].items():
        print(f"{attempts} {lift}: " +
              " / ".join(f"{a['weight_kg']} kg ({a['pct']}%)" for a in plan))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1714 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1714")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "notebook", "plates", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    ap.add_argument("--bar", type=float, default=20.0)
    ap.add_argument("--bodyweight", type=float, default=73.0)
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(analyze(demo_entries(), a.bodyweight), a.lang); return 0
        if a.cmd == "notebook":
            if not a.arg:
                print("usage: ara1714 notebook exemplo/treino.json", file=sys.stderr)
                return 2
            with open(a.arg, encoding="utf-8") as f:
                data = json.load(f)
            entries = data["entries"] if isinstance(data, dict) else data
            bw = data.get("bodyweight_kg", a.bodyweight) if isinstance(data, dict) else a.bodyweight
            show(analyze(entries, bw), a.lang); return 0
        if a.cmd == "plates":
            if not a.arg:
                print("usage: ara1714 plates 100 [--bar 15]", file=sys.stderr); return 2
            load = plate_load(float(a.arg), a.bar)
            print(f"{load['weight_kg']:.0f} kg on a {load['bar_kg']:.0f} kg bar: "
                  f"{' + '.join(str(p) for p in load['plates_per_side'])} kg per side")
            print("warm-up: " + " -> ".join(
                f"{s['weight_kg']:.0f} kg ({s['pct']}%)"
                for s in warmup_ramp(float(a.arg), a.bar)))
            return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg(demo_entries()))
            print("wrote", out); return 0
        if a.cmd == "serve":
            serve(); return 0
    except (ValueError, OSError, KeyError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 2
