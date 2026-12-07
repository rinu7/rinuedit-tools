import argparse
from decimal import Decimal
import unittest

from rinuedit_tools.cli import seconds


class SecondsTests(unittest.TestCase):
    def test_valid_values_return_decimal(self):
        cases = {
            "0": Decimal("0"),
            "0.5": Decimal("0.5"),
            "12.340": Decimal("12.340"),
            "42": Decimal("42"),
        }
        for value, expected in cases.items():
            with self.subTest(value=value):
                result = seconds(value)
                self.assertIsInstance(result, Decimal)
                self.assertEqual(result, expected)

    def test_negative_values_raise_argument_type_error(self):
        for value in ("-0.001", "-1", "-999.5"):
            with self.subTest(value=value):
                with self.assertRaises(argparse.ArgumentTypeError):
                    seconds(value)

    def test_nonnumeric_values_raise_argument_type_error(self):
        for value in ("", "abc", "1.2.3", "one second"):
            with self.subTest(value=value):
                with self.assertRaises(argparse.ArgumentTypeError):
                    seconds(value)

    def test_non_finite_values_raise_argument_type_error(self):
        for value in ("NaN", "sNaN", "Infinity", "-Infinity"):
            with self.subTest(value=value):
                with self.assertRaises(argparse.ArgumentTypeError):
                    seconds(value)


if __name__ == "__main__":
    unittest.main()
