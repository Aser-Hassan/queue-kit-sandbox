import unittest

from shop.tax_1 import tax_inside


class Tax(unittest.TestCase):
    def test_the_tax_is_the_part_inside_the_price(self):
        self.assertEqual(tax_inside(12200, 22), 2200)
        with self.assertRaises(ValueError):
            tax_inside(100, -1)

    def test_the_tax_is_rounded_down_to_the_whole_cent(self):
        # 10 at 22% holds 1.80 cents of tax: down is 1, the nearest cent would be 2
        self.assertEqual(tax_inside(10, 22), 1)
        # 3 at 100% holds 1.5 cents
        self.assertEqual(tax_inside(3, 100), 1)

    def test_a_rate_of_zero_holds_no_tax(self):
        self.assertEqual(tax_inside(1000, 0), 0)
