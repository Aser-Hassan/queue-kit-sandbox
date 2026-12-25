import unittest

from shop.minutes import minutes_in_seconds


class Minutes(unittest.TestCase):
    def test_a_minute_has_sixty_seconds(self):
        self.assertEqual(minutes_in_seconds(0), 0)
        self.assertEqual(minutes_in_seconds(3), 180)
