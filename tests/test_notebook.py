import json, os, re, sys, threading, unittest, urllib.request
from http.server import HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from olympic_notebook.core import (analyze, attempt_plan, chart_svg, demo_entries,
                                   plate_load, warmup_ramp)
from olympic_notebook.server import Handler
from olympic_notebook.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestNotebook(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_entries())
        self.assertEqual(s["best_kg"]["snatch"], 96)
        self.assertEqual(s["best_kg"]["clean_jerk"], 119)
        self.assertEqual(s["total_kg"], 215)
        self.assertEqual(s["total_per_bodyweight"], 2.95)
        self.assertEqual((s["made"], s["attempts"]), (51, 53))
        self.assertEqual(s["make_rate_pct"], 96.2)
        self.assertEqual(s["volume_kg"], 5190)
        self.assertEqual(s["sessions"], 7)
        self.assertEqual(s["weakest_phase"], "turnover")
        self.assertEqual(s["faults"]["bar_away"], 2)
        self.assertEqual(sum(s["zones_reps"].values()), 53)
        self.assertIn({"date": "2026-12-15", "lift": "clean_jerk", "weight_kg": 119.0},
                      s["pr_progression"])
        self.assertEqual(s["pr_progression"][-1]["weight_kg"], 96.0)

    def test_plates_and_warmup(self):
        self.assertEqual(plate_load(100)["plates_per_side"], [25.0, 15.0])
        self.assertEqual(plate_load(119)["plates_per_side"], [25.0, 20.0, 2.5, 2.0])
        self.assertEqual(plate_load(63, 15)["plates_per_side"], [20.0, 2.5, 1.5])
        self.assertEqual(plate_load(20)["plates_per_side"], [])
        ramp = warmup_ramp(119)
        self.assertEqual(ramp[0]["weight_kg"], 20)
        self.assertEqual(ramp[-1]["weight_kg"], 119)
        weights = [s["weight_kg"] for s in ramp]
        self.assertEqual(weights, sorted(set(weights)))

    def test_attempt_plan(self):
        plan = attempt_plan(96, 96.2)
        self.assertEqual([a["weight_kg"] for a in plan], [88, 92, 97])
        cautious = attempt_plan(96, 50)
        self.assertLess(cautious[0]["weight_kg"], plan[0]["weight_kg"])
        self.assertEqual(cautious[-1]["pct"], 97)

    def test_errors(self):
        with self.assertRaises(ValueError): analyze([])
        with self.assertRaises(ValueError):
            analyze([dict(demo_entries()[0], lift="bench")])
        with self.assertRaises(ValueError):
            analyze([dict(demo_entries()[0], date="15/12/2026")])
        with self.assertRaises(ValueError):
            analyze([dict(demo_entries()[0], technique={"setup": 9})])
        with self.assertRaises(ValueError):
            analyze([dict(demo_entries()[0], faults=["lazy"])])
        with self.assertRaises(ValueError): plate_load(10)
        with self.assertRaises(ValueError): plate_load(100, 10)
        with self.assertRaises(ValueError): plate_load(100.3)

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_entries()), chart_svg(demo_entries()))
        self.assertIn("Clean &amp; jerk", chart_svg(demo_entries()))

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1714-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        parts = re.split(r"\n(?:en|pt|es):\{", PAGE)[1:]
        self.assertEqual(len(parts), 3)
        key_sets = [set(re.findall(r"(?<![A-Za-z_])([A-Za-z_][A-Za-z0-9_]*):\"",
                                   part.split("}};")[0])) for part in parts]
        self.assertEqual(len(key_sets), 3)
        self.assertEqual(key_sets[0], key_sets[1])
        self.assertEqual(key_sets[1], key_sets[2])
        self.assertGreater(len(key_sets[0]), 40)
        for key in ["title", "subtitle", "loadLab", "technique", "faults", "limits"]:
            self.assertEqual(len(re.findall(r"(?<![A-Za-z])" + key + r':"', PAGE)), 3, key)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg",
                         "127.0.0.1:17140"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/treino.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(analyze(data["entries"], data["bodyweight_kg"])["total_kg"], 215)

    def test_server(self):
        srv = HTTPServer(("127.0.0.1", 0), Handler)
        port = srv.server_address[1]
        th = threading.Thread(target=srv.serve_forever, daemon=True); th.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r),
                                 {"ok": True, "agente": "ara1714", "porta": 17140})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["total_kg"], 215)
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/plates",
                data=json.dumps({"weight_kg": 119}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["plates_per_side"], [25.0, 20.0, 2.5, 2.0])
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/notebook",
                data=json.dumps({"entries": demo_entries()}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["make_rate_pct"], 96.2)
        finally:
            srv.shutdown()


if __name__ == "__main__":
    unittest.main()
