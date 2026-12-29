import unittest

from shop.pieces import items_count


class Pieces(unittest.TestCase):
    def test_it_adds_up_all_lines(self):
        self.assertEqual(items_count([2, 3, 1]), 6)
        self.assertEqual(items_count([]), 0)
