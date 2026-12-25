import tempfile
import unittest
from pathlib import Path
import pandas as pd
from analyze import DATA, FOCUS, compare, main, validate

class AnalyzerTests(unittest.TestCase):
    def setUp(self):
        self.data = pd.read_csv(DATA)

    def test_focus_and_direction(self):
        result = compare(self.data)
        self.assertEqual(set(result.error_code), set(FOCUS))
        self.assertAlmostEqual(result.set_index("error_code").loc["DET", "gap_pp"], 5.12)
        self.assertTrue(result.FCE_pct.is_monotonic_decreasing)

    def test_reject_duplicates(self):
        self.data.loc[1, "error_code"] = self.data.loc[0, "error_code"]
        with self.assertRaises(ValueError):
            validate(self.data)

    def test_reject_invalid_percentage(self):
        self.data.loc[0, "FCE_pct"] = 101
        with self.assertRaises(ValueError):
            validate(self.data)

    def test_reject_missing_focus(self):
        self.data.loc[self.data.error_code == "DET", "error_code"] = "MISSING"
        with self.assertRaises(ValueError):
            validate(self.data)

    def test_end_to_end(self):
        with tempfile.TemporaryDirectory() as tmp:
            main(DATA, tmp)
            for name in ("grammar_comparison.csv", "grammar_comparison.png", "percentage_point_gaps.png"):
                self.assertGreater((Path(tmp) / name).stat().st_size, 0)

if __name__ == "__main__":
    unittest.main()
