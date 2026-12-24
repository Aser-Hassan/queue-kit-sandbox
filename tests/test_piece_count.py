import unittest

from shop.piece_count import piece_count


class PieceCount(unittest.TestCase):
    def test_the_pieces_are_added(self):
        self.assertEqual(piece_count([2, 0, 1]), 3)
        self.assertEqual(piece_count([]), 0)
