import tempfile
import unittest
from pathlib import Path
from usage_toolkit import compare, load


class ComparisonTests(unittest.TestCase):
    def test_pairs_and_quality(self):
        rows = [("a", "baseline", "1", 100, True), ("a", "short", "1", 80, False),
                ("b", "baseline", "1", 20, True)]
        self.assertEqual(compare(rows), [("short", 1, -20.0, 1, 0, 1, 0)])

    def test_rejects_duplicate_rows(self):
        with tempfile.TemporaryDirectory() as temp:
            p = Path(temp) / "data.csv"
            p.write_text("task,variant,run,input_tokens,output_tokens,passed\na,baseline,1,1,2,true\na,baseline,1,1,2,true\n")
            with self.assertRaisesRegex(ValueError, "duplicate"):
                load(p)

    def test_zero_baseline_has_no_percentage(self):
        self.assertIsNone(compare([("a", "baseline", "1", 0, True), ("a", "x", "1", 1, True)])[0][2])

    def test_short_row_is_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            p = Path(temp) / "data.csv"
            p.write_text("task,variant,run,input_tokens,output_tokens,passed\na,baseline,1\n")
            with self.assertRaisesRegex(ValueError, "missing field"):
                load(p)


if __name__ == "__main__":
    unittest.main()
