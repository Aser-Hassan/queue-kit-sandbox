"""The total of an order, in whole cents."""


def subtotal(lines):
    """The sum of price times quantity over (price_cents, quantity) lines."""
    return sum(price * quantity for price, quantity in lines)


def total(lines, discount_pct=0):
    """The subtotal less `discount_pct` percent, rounded down to a whole cent."""
    if not 0 <= discount_pct <= 100:
        raise ValueError('a discount is 0 to 100 percent')
    return subtotal(lines) * (100 - discount_pct) // 100
