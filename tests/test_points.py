import unittest

from shop.points import points


class Points(unittest.TestCase):
    def test_only_full_steps_count(self):
        self.assertEqual((points(99), points(100), points(1250)), (0, 1, 12))

    def test_a_refund_gives_none_and_a_free_point_is_refused(self):
        self.assertEqual(points(-500), 0)
        with self.assertRaises(ValueError):
            points(100, 0)
