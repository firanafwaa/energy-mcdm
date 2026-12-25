import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from mcdm import calculate, read_panel, MODELS

DATA = Path(__file__).resolve().parents[1] / "data" / "synthetic.csv"


class RankingTests(unittest.TestCase):
    def setUp(self):
        self.panel = read_panel(DATA)

    def test_membership(self):
        for model, expected in zip(MODELS, [25, 25, 17, 17, 12]):
            self.assertEqual(len(calculate(self.panel, model)), expected)

    def test_missing_and_zero(self):
        self.assertNotIn("DEMO_18", calculate(self.panel, "R17"))
        self.panel["DEMO_18"][1] = 0
        self.assertIn("DEMO_18", calculate(self.panel, "R17"))

    def test_known_optimum(self):
        rows = {"A": [1, .8, 1, 1, 1, 0], "B": [2, .4, 2, .5, 2, 0],
                "C": [3, 0, 3, 0, 3, 0]}
        scores = calculate(rows, "R17")
        for key in ("VIKOR", "TOPSIS", "EDAS"):
            self.assertEqual([scores[f][key] for f in rows], [1, 2, 3])
        for key in ("Q", "CC", "AS"):
            self.assertAlmostEqual(scores["B"][key], .5)
        self.assertTrue(scores["A"]["compromise"])

    def test_ties(self):
        scores = calculate(dict.fromkeys("ABC", [0]*6), "R17")
        for row in scores.values():
            self.assertEqual((row["CC"], row["AS"], row["Q"]), (.5, .5, 0))
            self.assertTrue(row["compromise"])

    def test_sensitivity(self):
        low, high = [calculate(self.panel, "J", v) for v in (0, 1)]
        self.assertTrue(any(low[f]["Q"] != high[f]["Q"] for f in low))
        for f in low:
            self.assertEqual(low[f]["CC"], high[f]["CC"])
            self.assertEqual(low[f]["AS"], high[f]["AS"])
        with self.assertRaises(ValueError):
            calculate(self.panel, "J", 2)

    def test_invalid_rows(self):
        lines = DATA.read_text().splitlines()
        with TemporaryDirectory() as folder:
            file = Path(folder)/"bad.csv"
            for bad in (lines[:-1], lines + [lines[1]],
                        [lines[0], "A,2023,1,1.2,0,1,1,0", *lines[2:]]):
                file.write_text("\n".join(bad))
                with self.assertRaises(ValueError):
                    read_panel(file)

    def test_regression(self):
        second = calculate(self.panel, "R17")["DEMO_15"]
        self.assertAlmostEqual(second["Q"], .2510225701382395)
        self.assertAlmostEqual(second["CC"], .6495120153763358)
        self.assertAlmostEqual(second["AS"], .7827688984124261)
