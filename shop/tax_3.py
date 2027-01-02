"""The tax inside a price, in whole cents."""


def tax_inside(price_cents, rate_pct):
    """The part of a price that is tax, when the price holds it already, rounded down."""
    if rate_pct < 0:
        raise ValueError('a tax rate is 0 or more')
    return price_cents * rate_pct // (100 + rate_pct)
