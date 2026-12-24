"""The loyalty points of an order."""


def points(total_cents, cents_per_point=100):
    """One point for each full `cents_per_point` of the order's total."""
    if cents_per_point <= 0:
        raise ValueError('a point costs more than nothing')
    return max(total_cents, 0) // cents_per_point
