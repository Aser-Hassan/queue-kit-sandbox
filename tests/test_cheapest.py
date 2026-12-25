import unittest

from shop.cheapest import cheapest


class Cheapest(unittest.TestCase):
    def test_it_is_the_lowest_price(self):
        self.assertEqual(cheapest([300, 100, 200]), 100)

    def test_an_order_with_no_prices_is_0(self):
        self.assertEqual(cheapest([]), 0)
