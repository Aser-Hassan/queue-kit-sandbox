import unittest

from shop.line_count import line_count


class LineCount(unittest.TestCase):
    def test_empty_lines_are_left_out(self):
        self.assertEqual(line_count([2, 0, 1]), 2)
        self.assertEqual(line_count([]), 0)
