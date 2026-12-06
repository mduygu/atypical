"""Tests for skills/atypical/scripts/draw.py. Run: python3 -m unittest discover -s tests/atypical"""
import csv
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

SKILL = pathlib.Path(__file__).resolve().parents[2] / "skills" / "atypical"
SCRIPT = SKILL / "scripts" / "draw.py"
CATALOG = SKILL / "references" / "techniques.csv"
ENGINES = {
    "tail": {"wild", "absurdist", "quantum", "speculative_future"},
    "distant domain": {"biomimetic", "cultural", "creative"},
    "contradiction": {"constraint", "deep", "structured"},
    "persona": {"theatrical", "introspective_delight", "collaborative"},
}

with CATALOG.open(newline="", encoding="utf-8") as f:
    ROWS = {r["technique_name"]: r for r in csv.DictReader(f)}


def good_for(row):
    return {t for t in row["good_for"].split("|") if t}


def draw(log, kind="other"):
    out = subprocess.run(
        [sys.executable, str(SCRIPT), "--log", str(log), "--kind", kind],
        capture_output=True, text=True, check=True,
    )
    return json.loads(out.stdout)


class DrawTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.log = pathlib.Path(self.tmp.name) / "log.md"

    def tearDown(self):
        self.tmp.cleanup()

    def test_one_technique_per_engine_from_its_categories(self):
        picks = draw(self.log)
        self.assertEqual(set(picks), set(ENGINES))
        for engine, pick in picks.items():
            self.assertIn(pick["name"], ROWS)
            self.assertIn(pick["category"], ENGINES[engine])
            self.assertEqual(pick["description"], ROWS[pick["name"]]["description"])

    def test_skips_group_and_personal_only_techniques(self):
        for _ in range(20):
            for pick in draw(self.log, kind="product").values():
                row = ROWS[pick["name"]]
                self.assertNotEqual(row["audience"], "group")
                self.assertFalse(good_for(row) <= {"personal"}, pick["name"])

    def test_skips_techniques_named_in_the_log(self):
        pool = [
            r["technique_name"] for r in ROWS.values()
            if r["category"] in ENGINES["tail"] and r["audience"] != "group"
            and not good_for(r) <= {"personal"}
        ]
        keep = next(n for n in pool if not any(n in other for other in pool if other != n))
        self.log.write_text("\n".join(n for n in pool if n != keep), encoding="utf-8")
        for _ in range(5):
            self.assertEqual(draw(self.log)["tail"]["name"], keep)

    def test_missing_log_is_fine(self):
        self.assertFalse(self.log.exists())
        self.assertEqual(len(draw(self.log)), 4)


if __name__ == "__main__":
    unittest.main()
