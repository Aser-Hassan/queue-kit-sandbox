import unittest

from shop.euros import euros_in_cents


class Euros(unittest.TestCase):
    def test_a_euro_has_a_hundred_cents(self):
        self.assertEqual(euros_in_cents(0), 0)
        self.assertEqual(euros_in_cents(3), 300)
