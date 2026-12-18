import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from invoice_tracker.core import analyze, bucket_for, chart_svg, demo_input, next_step
from invoice_tracker.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestInvoices(unittest.TestCase):
    def test_demo(self):
        r = analyze(demo_input())
        self.assertEqual(r["kpis"][0]["value"], "BRL 28,100")
        self.assertEqual(r["kpis"][2]["value"], "BRL 17,400")
        self.assertEqual(len(r["items"]), 5)
        self.assertEqual(r["details"]["invoices"][0]["id"], "INV-1004")
    def test_buckets(self):
        self.assertEqual([bucket_for(d) for d in (-1, 0, 1, 30, 31, 60, 61, 90, 91)],
                         ["current", "current", "1-30", "1-30", "31-60", "31-60", "61-90", "61-90", "90+"])
    def test_next_steps(self):
        self.assertEqual(next_step({"status": "open"}, 10), "friendly_reminder")
        self.assertEqual(next_step({"status": "open"}, 45), "formal_notice")
        self.assertEqual(next_step({"status": "disputed"}, 45), "evidence_pack")
        self.assertEqual(next_step({"status": "open"}, 200), "professional_advice")
    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze({"invoices": []})
        bad = demo_input(); bad["invoices"][0]["status"] = "lost"
        with self.assertRaises(ValueError):
            analyze(bad)
        bad2 = demo_input(); bad2["invoices"][0]["due_date"] = "28/12/2026"
        with self.assertRaises(ValueError):
            analyze(bad2)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("90+", chart_svg())
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/faturas.json"), encoding="utf-8") as f:
            self.assertEqual(analyze(json.load(f))["kpis"][0]["value"], "BRL 28,100")
    def test_trilingual_page(self):
        for needle in ['"en":', '"pt":', '"es":', "localStorage", "ara1562-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        for key in ["title", "subtitle", "indicators", "next_steps", "run", "limits", "hero"]:
            self.assertEqual(len(re.findall(r'"' + key + r'":', PAGE)), 3, key)
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif", "127.0.0.1:15620"]:
                self.assertIn(link, txt, f)

if __name__ == "__main__":
    unittest.main()
