import unittest

from shop.dearest import dearest_line


class Dearest(unittest.TestCase):
    def test_it_is_the_line_that_costs_most(self):
        self.assertEqual(dearest_line([(100, 3), (250, 1)]), 300)

    def test_an_order_with_no_lines_is_0(self):
        self.assertEqual(dearest_line([]), 0)
