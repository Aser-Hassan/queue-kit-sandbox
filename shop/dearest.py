"""The dearest line of an order, in whole cents."""


def dearest_line(lines):
    """The most that one of the (price_cents, quantity) lines costs."""
    return max(price * quantity for price, quantity in lines)
