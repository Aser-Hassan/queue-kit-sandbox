"""The average line of an order, in whole cents."""


def average_line(lines):
    """The mean of price times quantity over (price_cents, quantity) lines, rounded down; 0 for an order with no lines."""
    if not lines:
        return 0
    return sum(price * quantity for price, quantity in lines) // len(lines)
