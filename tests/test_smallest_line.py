import unittest

from shop.smallest_line import smallest_line


class SmallestLine(unittest.TestCase):
    def test_the_smallest_line_counts(self):
        self.assertEqual(smallest_line([2, 5, 1]), 1)
        self.assertEqual(smallest_line([]), 0)
