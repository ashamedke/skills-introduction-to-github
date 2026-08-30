import unittest

import calculator


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculator.add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(calculator.subtract(5, 3), 2)

    def test_multiply(self):
        self.assertEqual(calculator.multiply(4, 3), 12)

    def test_divide(self):
        self.assertEqual(calculator.divide(10, 2), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculator.divide(1, 0)

    def test_calculate_dispatch(self):
        self.assertEqual(calculator.calculate(7, "+", 2), 9)
        self.assertEqual(calculator.calculate(7, "-", 2), 5)
        self.assertEqual(calculator.calculate(7, "*", 2), 14)
        self.assertEqual(calculator.calculate(8, "/", 2), 4)

    def test_calculate_unsupported_operator(self):
        with self.assertRaises(ValueError):
            calculator.calculate(1, "%", 2)


if __name__ == "__main__":
    unittest.main()
