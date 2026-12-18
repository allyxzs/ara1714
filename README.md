# ARA 1714 — Olympic Lifting Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1714 demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1714 logo">

**Chalk up. Your snatch and clean-and-jerk notebook — technique, load and attempts, on your own platform.**

ARA 1714 is a local, private notebook for Olympic weightlifting. Log every
session (lift, weight, sets × reps, made or missed, RPE, technique scores per
phase and recurring faults) and it computes your best snatch and clean & jerk,
your total, make rate, training volume, intensity zones, weakest technique
phase, most frequent faults, a plate-loading breakdown, a warm-up ramp and a
competition attempt plan. Python standard library only, zero dependencies,
nothing leaves your machine.

> ⚠️ A notebook, not a coach or medical advice. Learn technique with a
> qualified coach, progress loads gradually and stop if something hurts.

## What it does

- **Best lifts & total** — best made snatch + clean & jerk, total per
  bodyweight, and PR progression over time.
- **Make rate & volume** — made/total attempts and total kilos lifted.
- **Intensity zones** — reps under 70%, 70–80%, 80–90% and 90%+ of each best.
- **Technique phases** — setup, pull, turnover, catch and recovery scored
  1–5, with the weakest phase highlighted.
- **Recurring faults** — early arm bend, bar away, press-out, short split…
  counted across the log.
- **Plate lab** — drag the target load on the chalk-dusted platform and see
  the barbell build itself: plates per side for a 20 kg or 15 kg bar
  (including change plates) plus a warm-up ramp to the target.
- **Attempt plan** — opener / second / third suggestions from your best and
  make rate (a shaky make rate opens lighter).
- **Trilingual** — full interface in English, Portuguese and Spanish with a
  selector; English by default, preference saved in your browser.

## Demo

```console
$ ./bin/ara1714 demo
ARA 1714 — Olympic Lifting Notebook (demo, 2026-12-18)
- 2026-11-24 clean_jerk       98 kg 3x2 ok  RPE 7
...
- 2026-12-15 snatch           96 kg 1x1 ok  RPE 9
best: clean_jerk 119 kg, front_squat 118 kg, jerk 112 kg, power_snatch 74 kg, snatch 96 kg
total 215 kg (2.95x BW) · make rate 96.2% (51/53) · volume 5190 kg · weakest phase: turnover
faults: shallow_dip x2, bar_away x2, split_short x2, press_out x2, early_arm_bend x1, slow_turnover x1, forward_jump x1
attempts snatch: 88 kg (92%) / 92 kg (96%) / 97 kg (101%)
attempts clean_jerk: 109 kg (92%) / 114 kg (96%) / 120 kg (101%)

$ ./bin/ara1714 plates 119
119 kg on a 20 kg bar: 25.0 + 20.0 + 2.5 + 2.0 kg per side
warm-up: 20 kg (17%) -> 48 kg (40%) -> 65 kg (55%) -> 83 kg (70%) -> 95 kg (80%) -> 105 kg (88%) -> 112 kg (94%) -> 119 kg (100%)
```

The demo is a fixed fictional training block (deterministic, offline).

![ARA 1714 interface](assets/print.png)

![Best lifts per session](assets/grafico.svg)

## Run it

Requires Python 3.10+. No dependencies to install.

```bash
./bin/ara1714 demo                      # fictional training block
./bin/ara1714 notebook exemplo/treino.json   # your log as JSON
./bin/ara1714 plates 119                # plates per side + warm-up ramp
./bin/ara1714 plates 63 --bar 15        # women's bar
./bin/ara1714 grafico assets/grafico.svg
./bin/ara1714 serve                     # http://127.0.0.1:17140
./bin/ara1714 --version
make check                              # tests + chart diff + demo
```

CLI summaries accept `--lang en|pt|es` and `--bodyweight KG`.

### Log format

```json
{"bodyweight_kg": 73, "entries": [
  {"date": "2026-12-15", "lift": "snatch", "weight_kg": 96, "sets": 1,
   "reps": 1, "made": true, "rpe": 9,
   "technique": {"setup": 5, "pull": 5, "turnover": 4, "catch": 5, "recovery": 5},
   "faults": []}
]}
```

Lifts: `snatch`, `clean_jerk`, `power_snatch`, `power_clean`, `clean`,
`jerk`, `front_squat`, `back_squat`.

## API (local only)

The server binds **127.0.0.1:17140** only.

| Route | Description |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1714", "porta": 17140}` |
| `GET /api/demo` | Full analysis of the demo block |
| `POST /api/notebook` | `{"entries": [...], "bodyweight_kg": 73}` → analysis |
| `POST /api/plates` | `{"weight_kg": 119, "bar_kg": 20}` → plates + warm-up |

## Tests

```bash
make check   # unittest suite (incl. trilingual page + READMEs), chart diff, demo
```

## Privacy

Local-first by design: the server listens only on `127.0.0.1:17140`, there is
no telemetry, no CDN and no external request. Your log never leaves the
machine unless you share the file yourself.

## Honest limits

- Attempt and warm-up suggestions are arithmetic rules of thumb, not coaching.
- Plate math assumes the standard plate set (25…0.5 kg incl. change plates)
  and 1 kg total increments.
- Technique scores and faults are whatever you log — the notebook counts
  them, it cannot see your lifts.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
