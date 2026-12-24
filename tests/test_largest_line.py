import unittest

from shop.largest_line import largest_line


class LargestLine(unittest.TestCase):
    def test_the_largest_line_counts(self):
        self.assertEqual(largest_line([2, 5, 1]), 5)
        self.assertEqual(largest_line([]), 0)
