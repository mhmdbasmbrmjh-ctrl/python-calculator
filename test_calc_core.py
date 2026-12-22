import json
import tempfile
import unittest
from pathlib import Path

from calc_core import calculate
from storage import save_history_json, save_history_txt


class TestCalculatorCore(unittest.TestCase):
    def test_basic_operations(self):
        self.assertEqual(calculate(15, "*", 4), 60)
        self.assertEqual(calculate(100, "/", 5), 20.0)
        self.assertAlmostEqual(calculate(16, "sqrt"), 4.0)
        self.assertEqual(calculate(2, "**", 5), 32)
        self.assertEqual(calculate(17, "%", 5), 2)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(10, "/", 0)
        with self.assertRaises(ZeroDivisionError):
            calculate(10, "%", 0)

    def test_negative_sqrt(self):
        with self.assertRaises(ValueError):
            calculate(-9, "sqrt")

    def test_storage_txt_and_json(self):
        history = ["15 * 4 = 60", "√16 = 4.0"]
        with tempfile.TemporaryDirectory() as tmp_dir:
            txt_path = save_history_txt(history, str(Path(tmp_dir) / "history.txt"))
            json_path = save_history_json(history, str(Path(tmp_dir) / "history.json"))

            txt_content = txt_path.read_text(encoding="utf-8")
            self.assertIn("1. 15 * 4 = 60", txt_content)
            self.assertIn("2. √16 = 4.0", txt_content)

            json_content = json.loads(json_path.read_text(encoding="utf-8"))
            self.assertEqual(json_content, history)


if __name__ == "__main__":
    unittest.main()
