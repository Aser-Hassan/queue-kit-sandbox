import unittest

from shop.tax_1 import tax_inside


class Tax(unittest.TestCase):
    def test_the_tax_is_the_part_inside_the_price(self):
        self.assertEqual(tax_inside(12200, 22), 2200)
        with self.assertRaises(ValueError):
            tax_inside(100, -1)
