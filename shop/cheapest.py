"""The cheapest price of an order, in whole cents."""


def cheapest(prices_cents):
    """The lowest of the prices; 0 for an order with no prices."""
    return min(prices_cents, default=0)
