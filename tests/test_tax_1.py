import unittest

from shop.tax_1 import tax_inside


class Tax(unittest.TestCase):
    def test_the_tax_is_the_part_inside_the_price(self):
        self.assertEqual(tax_inside(12200, 22), 2200)
        with self.assertRaises(ValueError):
            tax_inside(100, -1)

    def test_the_tax_is_rounded_down_to_the_whole_cent(self):
        # 105 at 10% holds 9.54.. of tax: down is 9, nearest would be 10
        self.assertEqual(tax_inside(105, 10), 9)

    def test_a_rate_of_0_holds_no_tax(self):
        self.assertEqual(tax_inside(500, 0), 0)
