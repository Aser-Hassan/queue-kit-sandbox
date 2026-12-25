import unittest

from shop.weeks import weeks_in_days


class Weeks(unittest.TestCase):
    def test_a_week_has_seven_days(self):
        self.assertEqual(weeks_in_days(0), 0)
        self.assertEqual(weeks_in_days(3), 21)
