import unittest
from calc_core import calculate


class TestCalculatorCore(unittest.TestCase):
    def test_basic_operations(self):
        self.assertEqual(calculate(15, "*", 4), 60)
        self.assertEqual(calculate(100, "/", 5), 20.0)
        self.assertAlmostEqual(calculate(16, "sqrt"), 4.0)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(10, "/", 0)

    def test_negative_sqrt(self):
        with self.assertRaises(ValueError):
            calculate(-9, "sqrt")


if __name__ == "__main__":
    unittest.main()
