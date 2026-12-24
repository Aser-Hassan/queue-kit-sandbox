import unittest

from shop.piece_count import piece_count


class PieceCount(unittest.TestCase):
    def test_the_pieces_are_added(self):
        self.assertEqual(piece_count([2, 0, 1]), 3)
        self.assertEqual(piece_count([]), 0)

    def test_a_negative_quantity_counts_like_the_subtotal_counts_it(self):
        self.assertEqual(piece_count([3, -1]), 2)
