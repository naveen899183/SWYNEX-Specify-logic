import csv
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from controller import controller


class ControllerTests(unittest.TestCase):
    def test_all_supplied_practice_rows(self):
        csv_path = Path(__file__).resolve().parents[1] / "working" / "practice-data.csv"
        with csv_path.open(newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                values = [int(row[key]) for key in ("reset", "enable", "input_a", "input_b")]
                expected = int(row["expected_output"])
                with self.subTest(case=row["case_id"]):
                    self.assertEqual(controller(*values), expected)

    def test_missing_input_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Missing input_b"):
            controller(0, 1, 1, None)

    def test_invalid_input_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Invalid input_a"):
            controller(0, 1, 2, 1)

    def test_only_enabled_unreset_all_high_case_is_one(self):
        self.assertEqual(controller(0, 1, 1, 1), 1)
        self.assertEqual(controller(1, 1, 1, 1), 0)
        self.assertEqual(controller(0, 0, 1, 1), 0)


if __name__ == "__main__":
    unittest.main()
