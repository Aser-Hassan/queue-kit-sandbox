"""The total of an order, in whole cents."""


def subtotal(lines):
    """The sum of price times quantity over (price_cents, quantity) lines."""
    return sum(price * quantity for price, quantity in lines)


def total(lines, discount_pct=0):
    """The subtotal less `discount_pct` percent, rounded down to a whole cent."""
    if not 0 <= discount_pct <= 100:
        raise ValueError('a discount is 0 to 100 percent')
    return subtotal(lines) * (100 - discount_pct) // 100


FREE_SHIPPING_FROM = 5000
SHIPPING = 495


def with_shipping(lines, discount_pct=0):
    """The total with shipping: free when the total to pay is 50.00 or more, and nothing for an empty order."""
    to_pay = total(lines, discount_pct)
    if not lines or to_pay >= FREE_SHIPPING_FROM:
        return to_pay
    return to_pay + SHIPPING


def with_voucher(lines, voucher_cents, min_order=0):
    """The total less a voucher in whole cents. The voucher counts from an order of `min_order` cents on, never brings
    the total below zero, and a negative voucher is refused."""
    if voucher_cents < 0:
        raise ValueError('a voucher is not negative')
    to_pay = total(lines)
    if to_pay >= min_order:
        return max(to_pay - voucher_cents, 0)
    return to_pay
