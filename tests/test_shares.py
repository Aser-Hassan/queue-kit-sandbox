import unittest

from shop.shares import shares


class Shares(unittest.TestCase):
    def test_the_parts_add_up_and_the_first_carry_what_is_left(self):
        self.assertEqual(shares(1000, 3), [334, 333, 333])
        self.assertEqual(sum(shares(1001, 7)), 1001)

    def test_nobody_is_refused(self):
        with self.assertRaises(ValueError):
            shares(100, 0)
