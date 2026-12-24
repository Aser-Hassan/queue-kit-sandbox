import unittest

from shop.dozens import dozens_in_pieces


class Dozens(unittest.TestCase):
    def test_a_dozen_has_twelve_pieces(self):
        self.assertEqual(dozens_in_pieces(0), 0)
        self.assertEqual(dozens_in_pieces(3), 36)
