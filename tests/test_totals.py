import unittest

from shop.totals import subtotal, total, with_shipping, with_voucher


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

    def test_a_large_order_ships_free_and_a_small_one_does_not(self):
        self.assertEqual(with_shipping([(6000, 1)]), 6000)
        self.assertEqual(with_shipping([(1000, 1)]), 1495)

    def test_free_shipping_counts_the_total_after_the_discount(self):
        self.assertEqual(with_shipping([(6000, 1)], 20), 4800 + 495)

    def test_an_order_of_exactly_50_00_ships_free(self):
        self.assertEqual(with_shipping([(5000, 1)]), 5000)
        self.assertEqual(with_shipping([(5000, 2)], 50), 5000)

    def test_an_empty_order_pays_no_shipping(self):
        self.assertEqual(with_shipping([]), 0)

    def test_a_voucher_comes_off_the_total(self):
        self.assertEqual(with_voucher([(2000, 1)], 500, min_order=1000), 1500)
        self.assertEqual(with_voucher([(900, 1)], 500, min_order=1000), 900)

    def test_a_voucher_counts_from_exactly_min_order(self):
        self.assertEqual(with_voucher([(1000, 1)], 500, min_order=1000), 500)

    def test_a_voucher_never_brings_the_total_below_zero(self):
        self.assertEqual(with_voucher([(300, 1)], 500), 0)

    def test_a_negative_voucher_is_refused(self):
        with self.assertRaises(ValueError):
            with_voucher([(2000, 1)], -500)
        with self.assertRaises(ValueError):
            with_voucher([(900, 1)], -500, min_order=1000)


if __name__ == '__main__':
    unittest.main()
