import unittest

from shop.delivery_2 import delivery


class Delivery(unittest.TestCase):
    def test_it_is_free_from_the_limit_on(self):
        self.assertEqual((delivery(4999), delivery(5000)), (499, 0))
