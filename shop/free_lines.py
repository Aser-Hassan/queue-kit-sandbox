"""The lines of an order that cost nothing."""


def free_lines(prices_cents):
    """How many of the prices, in whole cents, are 0."""
    return sum(1 for price in prices_cents if price == 0)
