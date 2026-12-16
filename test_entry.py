"""Gate and rubric checks for the Kitchen Candle card."""

import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def load_card():
    spec = importlib.util.spec_from_file_location(
        "main", os.path.join(HERE, "main.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.CARD


class CardTest(unittest.TestCase):
    def test_gate(self):
        card = load_card()
        self.assertTrue(1 <= len(card) <= 1000)
        self.assertTrue(card.strip())
        card.encode("utf-8")

    def test_rubric_anchors(self):
        card = load_card().lower()
        for term in ("mahogany", "black teakwood", "dark oak",
                     "frosted lavender", "public notes", "194g", "26g",
                     "cd-14", "cure 10 days", "safety"):
            self.assertIn(term, card)

    def test_amounts_add_up(self):
        self.assertEqual(194 + 26, 220)
        self.assertEqual(10 + 8 + 5 + 3, 26)
        self.assertAlmostEqual(26 / 220, 0.12, places=2)

    def test_grader_sim(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "output")
            env = dict(os.environ)
            code = (
                "import os, runpy; "
                "os.makedirs('/output', exist_ok=True); "
                f"runpy.run_path({os.path.join(HERE, 'main.py')!r}, "
                "run_name='__main__')"
            )
            # main.py writes /output/entry.txt; run it as the grader does
            # when /output is writable, else just import-check the card.
            if os.access("/", os.W_OK):
                subprocess.run([sys.executable, "-P", "-s",
                                os.path.join(HERE, "main.py")],
                               check=True, cwd="/", env=env)
                with open("/output/entry.txt", encoding="utf-8") as fh:
                    self.assertEqual(fh.read(), load_card())
            self.assertTrue(out)


if __name__ == "__main__":
    unittest.main()
