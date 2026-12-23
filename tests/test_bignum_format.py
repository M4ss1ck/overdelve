import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "tools"))
from bignum_format import format_number, suffix


class FormatTest(unittest.TestCase):
    def test_sequence(self):
        cases = {
            (0, 0): "0", (0.5, 0): "0", (7.9, 0): "7", (999, 0): "999",
            (1, 3): "1.00k", (1.5, 3): "1.50k", (1, 6): "1.00M", (1, 9): "1.00B",
            (1, 12): "1.00T", (999, 12): "999T", (1, 15): "1.00aa", (1, 18): "1.00ab",
            (12.34, 15): "12.3aa", (-1, 6): "-1.00M",
        }
        for args, text in cases.items():
            self.assertEqual(format_number(*args), text, args)

    def test_rounds_down(self):
        self.assertEqual(format_number(999_999), "999k")
        self.assertEqual(format_number(1.999, 3), "1.99k")

    def test_letters_roll_over(self):
        self.assertEqual(suffix(5 + 25), "az")
        self.assertEqual(suffix(5 + 26), "ba")
        self.assertEqual(suffix(5 + 26**2 - 1), "zz")
        self.assertEqual(suffix(5 + 26**2), "aaa")
        self.assertEqual(suffix(5 + 26**2 + 26**3), "aaaa")

    def test_suffixes_are_unique(self):
        names = [suffix(i) for i in range(20_000)]
        self.assertEqual(len(names), len(set(names)))


if __name__ == "__main__":
    unittest.main()
