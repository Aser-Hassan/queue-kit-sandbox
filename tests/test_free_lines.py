import unittest

from shop.free_lines import free_lines


class FreeLines(unittest.TestCase):
    def test_it_counts_the_prices_of_0(self):
        self.assertEqual(free_lines([0, 250, 0]), 2)

    def test_an_order_without_lines_has_none(self):
        self.assertEqual(free_lines([]), 0)
