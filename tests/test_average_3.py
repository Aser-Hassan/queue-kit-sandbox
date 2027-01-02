import unittest

from shop.average_3 import average_line


class Average(unittest.TestCase):
    def test_it_is_the_mean_line(self):
        self.assertEqual(average_line([(100, 1), (300, 1)]), 200)

    def test_an_order_without_lines_gives_0(self):
        self.assertEqual(average_line([]), 0)
