import unittest

from shop.totals import subtotal, total, with_voucher


class Totals(unittest.TestCase):
    def test_the_subtotal_counts_every_line(self):
        self.assertEqual(subtotal([(250, 2), (100, 1)]), 600)
        self.assertEqual(subtotal([]), 0)

    def test_a_discount_comes_off_the_subtotal(self):
        self.assertEqual(total([(999, 1)], 10), 899)
        self.assertEqual(total([(999, 1)]), 999)

    def test_a_discount_outside_0_to_100_is_refused(self):
        for wrong in (-1, 101):
            with self.assertRaises(ValueError):
                total([(100, 1)], wrong)

    def test_a_voucher_comes_off_the_total(self):
        self.assertEqual(with_voucher([(2000, 1)], 500, min_order=1000), 1500)
        self.assertEqual(with_voucher([(900, 1)], 500, min_order=1000), 900)


if __name__ == '__main__':
    unittest.main()
